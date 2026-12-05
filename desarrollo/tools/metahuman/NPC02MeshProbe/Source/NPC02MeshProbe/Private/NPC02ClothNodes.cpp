#include "NPC02ClothNodes.h"

#include "NPC02MeshProbeLibrary.h"
#include "ChaosClothAsset/ClothComponent.h"
#include "ChaosClothAsset/ClothAssetBase.h"
#include "ChaosClothAsset/ClothAssetInteractor.h"
#include "ChaosClothAsset/ClothSimulationProxy.h"
#include "ChaosClothAsset/CollectionClothFacade.h"
#include "ClothingSystemRuntimeTypes.h"
#include "Dataflow/DataflowAssetEditUtils.h"
#include "Dataflow/DataflowEdNode.h"
#include "Dataflow/DataflowObject.h"
#include "Dom/JsonObject.h"
#include "EdGraph/EdGraph.h"
#include "EdGraph/EdGraphPin.h"
#include "EdGraph/EdGraphSchema.h"
#include "Engine/SkeletalMesh.h"
#include "GPUSkinPublicDefs.h"
#include "Misc/FileHelper.h"
#include "PhysicsAssetUtils.h"
#include "PhysicsEngine/PhysicsAsset.h"
#include "PhysicsEngine/SkeletalBodySetup.h"
#include "Rendering/SkeletalMeshRenderData.h"
#include "Serialization/JsonSerializer.h"

DEFINE_LOG_CATEGORY_STATIC(LogNPC02Cloth, Log, All);

FNPC02PostTransferNode::FNPC02PostTransferNode(const UE::Dataflow::FNodeParameters& Params, FGuid Guid)
    : FDataflowNode(Params, Guid)
{
    RegisterInputConnection(&Collection);
    RegisterOutputConnection(&Collection, &Collection);
}

namespace
{
struct FVertexEdit
{
    FVector3f Position;
    TArray<int32> Bones;
    TArray<float> Weights;
};

bool DecodePatch(const FString& Json, const FReferenceSkeleton& Skeleton, TArray<FVertexEdit>& Edits)
{
    TSharedPtr<FJsonObject> Document;
    const TArray<TSharedPtr<FJsonValue>>* Rows = nullptr;
    if (!FJsonSerializer::Deserialize(TJsonReaderFactory<>::Create(Json), Document) ||
        !Document || !Document->TryGetArrayField(TEXT("edits"), Rows) || Rows->IsEmpty())
    {
        return false;
    }
    for (const TSharedPtr<FJsonValue>& Row : *Rows)
    {
        const auto& Object = Row->AsObject();
        const TArray<TSharedPtr<FJsonValue>>* Point = nullptr;
        const TSharedPtr<FJsonObject>* BoneWeights = nullptr;
        if (!Object || !Object->TryGetArrayField(TEXT("position"), Point) || Point->Num() != 3 ||
            !Object->TryGetObjectField(TEXT("weights"), BoneWeights) ||
            (*BoneWeights)->Values.IsEmpty() || (*BoneWeights)->Values.Num() > MAX_TOTAL_INFLUENCES)
        {
            return false;
        }
        FVertexEdit& Edit = Edits.AddDefaulted_GetRef();
        // NPC02 OBJ space is metres with the sign of Y reversed.
        Edit.Position = FVector3f((*Point)[0]->AsNumber() * 100., -(*Point)[1]->AsNumber() * 100., (*Point)[2]->AsNumber() * 100.);
        double Total = 0;
        for (const auto& Pair : (*BoneWeights)->Values)
        {
            const int32 Index = Skeleton.FindBoneIndex(FName(*Pair.Key));
            const double Weight = Pair.Value->AsNumber();
            if (Index == INDEX_NONE || !FMath::IsFinite(Weight) || Weight <= 0 || Weight > 1)
            {
                return false;
            }
            Edit.Bones.Add(Index);
            Edit.Weights.Add(static_cast<float>(Weight));
            Total += Weight;
        }
        if (FMath::Abs(Total - 1.) > 1.e-5)
        {
            return false;
        }
    }
    return true;
}

bool ApplyPatch(UE::Chaos::ClothAsset::FCollectionClothFacade& Cloth, const FString& Json)
{
    const USkeletalMesh* Target = Cast<USkeletalMesh>(Cloth.GetSkeletalMeshSoftObjectPathName().ResolveObject());
    TArray<FVertexEdit> Edits;
    if (!Target || !DecodePatch(Json, Target->GetRefSkeleton(), Edits))
    {
        UE_LOG(LogNPC02Cloth, Warning, TEXT("NPC02 patch skipped: missing target rig or invalid weights (%s)."),
            *Cloth.GetSkeletalMeshSoftObjectPathName().ToString());
        return false;
    }

    const auto Positions = Cloth.GetRenderPosition();
    TMap<int32, int32> Mapping;
    for (int32 EditIndex = 0; EditIndex < Edits.Num(); ++EditIndex)
    {
        bool bMatched = false;
        for (int32 Vertex = 0; Vertex < Positions.Num(); ++Vertex)
        {
            if (FVector3f::DistSquared(Positions[Vertex], Edits[EditIndex].Position) < FMath::Square(0.002f))
            {
                if (Mapping.Contains(Vertex))
                {
                    return false;
                }
                Mapping.Add(Vertex, EditIndex);
                bMatched = true;
            }
        }
        if (!bMatched)
        {
            UE_LOG(LogNPC02Cloth, Warning, TEXT("NPC02 patch skipped: bind vertex %d of %d was not found."), EditIndex, Edits.Num());
            return false;
        }
    }

    auto Indices = Cloth.GetRenderBoneIndices();
    auto Weights = Cloth.GetRenderBoneWeights();
    for (const auto& Pair : Mapping)
    {
        const FVertexEdit& Edit = Edits[Pair.Value];
        Indices[Pair.Key] = Edit.Bones;
        Weights[Pair.Key] = Edit.Weights;
    }
    UE_LOG(LogNPC02Cloth, Display, TEXT("NPC02 post-transfer weights: %d render vertices, target %s."),
        Mapping.Num(), *Target->GetName());
    return true;
}
}

void FNPC02PostTransferNode::Evaluate(UE::Dataflow::FContext& Context, const FDataflowOutput* Out) const
{
    if (!Out->IsA(&Collection))
    {
        return;
    }
    if (PatchJson.IsEmpty())
    {
        // The control passes the input through without rebuilding the collection.
        SetValue(Context, GetValue(Context, &Collection), &Collection);
        return;
    }
    auto Copy = MakeShared<FManagedArrayCollection>(GetValue(Context, &Collection));
    UE::Chaos::ClothAsset::FCollectionClothFacade Cloth(Copy);
    ApplyPatch(Cloth, PatchJson);
    SetValue(Context, MoveTemp(*Copy), &Collection);
}

FNPC02AxillaMapNode::FNPC02AxillaMapNode(const UE::Dataflow::FNodeParameters& Params, FGuid Guid)
    : FDataflowNode(Params, Guid)
{
    RegisterInputConnection(&Collection);
    RegisterOutputConnection(&Collection, &Collection);
}

void FNPC02AxillaMapNode::Evaluate(UE::Dataflow::FContext& Context, const FDataflowOutput* Out) const
{
    if (!Out->IsA(&Collection))
    {
        return;
    }
    auto Copy = MakeShared<FManagedArrayCollection>(GetValue(Context, &Collection));
    UE::Chaos::ClothAsset::FCollectionClothFacade Cloth(Copy);
    const auto Positions = Cloth.GetSimPosition3D();
    const FName MapName(TEXT("NPC02Axilla"));
    Cloth.AddWeightMap(MapName);
    auto Map = Cloth.GetWeightMap(MapName);
    for (int32 Index = 0; Index < Positions.Num(); ++Index)
    {
        const FVector3f& Point = Positions[Index];
        const float X = FMath::Abs(Point.X);
        Map[Index] = FMath::SmoothStep(10.f, 18.f, X)
            * (1.f - FMath::SmoothStep(27.f, 32.f, X))
            * FMath::SmoothStep(112.f, 126.f, Point.Z);
    }
    SetValue(Context, MoveTemp(*Copy), &Collection);
}

FString UNPC02MeshProbeLibrary::InsertPostTransferProbe(UDataflow* Graph, const FString& PatchJson)
{
    if (!Graph || !Graph->GetPathName().StartsWith(TEXT("/Game/NPC02_RI02/")))
    {
        return TEXT("error: diagnostic graph must be a copy in /Game/NPC02_RI02/");
    }
    const auto Dataflow = Graph->GetDataflow();
    const auto Transfer = Dataflow->FindBaseNode(TEXT("Branch_TransferSkinWeights"));
    if (!Transfer)
    {
        return TEXT("error: stock native weight transfer branch not found");
    }
    UDataflowEdNode* Parent = Graph->FindEdNodeByDataflowNodeGuid(Transfer->GetGuid());
    UEdGraphPin* Result = Parent ? Parent->FindPin(TEXT("Result"), EGPD_Output) : nullptr;
    if (!Result || Result->LinkedTo.IsEmpty())
    {
        return TEXT("error: stock transfer output not connected");
    }
    const TArray<UEdGraphPin*> Targets(Result->LinkedTo);
    UEdGraph* Subgraph = Parent->GetGraph();
    UDataflowEdNode* Edited = UE::Dataflow::FEditAssetUtils::AddNewNode(
        Subgraph, FVector2D(Parent->NodePosX, Parent->NodePosY - 240),
        TEXT("NPC02_PostTransfer"), FNPC02PostTransferNode::StaticType(), nullptr);
    if (!Edited)
    {
        return TEXT("error: failed to add the probe to the resize subgraph");
    }
    const auto DataNode = Dataflow->FindBaseNode(TEXT("NPC02_PostTransfer"));
    UEdGraphPin* Input = Edited->FindPin(TEXT("Collection"), EGPD_Input);
    UEdGraphPin* Output = Edited->FindPin(TEXT("Collection"), EGPD_Output);
    const UEdGraphSchema* Schema = Subgraph->GetSchema();
    if (!DataNode || !Input || !Output || !Schema->TryCreateConnection(Result, Input))
    {
        return TEXT("error: could not connect native weight transfer to the probe");
    }
    static_cast<FNPC02PostTransferNode&>(*DataNode).PatchJson = PatchJson;
    for (UEdGraphPin* Pin : Targets)
    {
        if (!Schema->TryCreateConnection(Output, Pin))
        {
            return TEXT("error: could not connect the checked collection to the original output");
        }
    }
    Graph->MarkPackageDirty();
    return FString::Printf(TEXT("output_connections=%d"), Targets.Num());
}

UPhysicsAsset* UNPC02MeshProbeLibrary::CreateClothProbeColliders(USkeletalMesh* Mesh, const FString& PackagePath)
{
    if (!Mesh || !PackagePath.StartsWith(TEXT("/Game/NPC02_RI02/")))
    {
        return nullptr;
    }
    UPackage* Package = CreatePackage(*PackagePath);
    const FName Name(*FPackageName::GetLongPackageAssetName(PackagePath));
    if (FindObjectFast<UPhysicsAsset>(Package, Name))
    {
        return nullptr;
    }
    UPhysicsAsset* Asset = NewObject<UPhysicsAsset>(Package, Name, RF_Public | RF_Standalone);
    FPhysAssetCreateParams Params;
    Params.MinBoneSize = 7.f;
    Params.VertWeight = EVW_AnyWeight;
    Params.bCreateConstraints = false;
    FText Error;
    if (!FPhysicsAssetUtils::CreateFromSkeletalMesh(Asset, Mesh, Params, Error, false, false))
    {
        UE_LOG(LogNPC02Cloth, Warning, TEXT("Collider fit failed: %s"), *Error.ToString());
        return nullptr;
    }
    const TSet<FName> Keep = {TEXT("spine_02"), TEXT("spine_03"), TEXT("spine_04"), TEXT("spine_05"),
        TEXT("clavicle_l"), TEXT("clavicle_r"), TEXT("upperarm_l"), TEXT("upperarm_r"), TEXT("lowerarm_l"), TEXT("lowerarm_r")};
    for (int32 Index = Asset->SkeletalBodySetups.Num() - 1; Index >= 0; --Index)
    {
        if (!Keep.Contains(Asset->SkeletalBodySetups[Index]->BoneName))
        {
            FPhysicsAssetUtils::DestroyBody(Asset, Index);
        }
    }
    Asset->UpdateBodySetupIndexMap();
    Asset->UpdateBoundsBodiesArray();
    Asset->MarkPackageDirty();
    return Asset->SkeletalBodySetups.IsEmpty() ? nullptr : Asset;
}

FString UNPC02MeshProbeLibrary::AddClothProbeArmColliders(UPhysicsAsset* Asset, USkeletalMesh* Mesh)
{
    if (!Asset || !Mesh || !Asset->GetPathName().StartsWith(TEXT("/Game/NPC02_RI02/")))
    {
        return TEXT("error: diagnostic PhysicsAsset and reference mesh required");
    }
    const FSkeletalMeshRenderData* Render = Mesh->GetResourceForRendering();
    if (!Render || !Render->LODRenderData.IsValidIndex(0))
    {
        return TEXT("error: reference body LOD0 unavailable");
    }
    const auto& Vertices = Render->LODRenderData[0].StaticVertexBuffers.PositionVertexBuffer;
    const FReferenceSkeleton& Ref = Mesh->GetRefSkeleton();
    // A native capsule fitted to the middle of each limb segment. The
    // midsection leaves the nearby torso and wrist out of the radius estimate.
    const TPair<FName, FName> Segments[] = {
        {TEXT("upperarm_l"), TEXT("lowerarm_l")}, {TEXT("upperarm_r"), TEXT("lowerarm_r")},
        {TEXT("lowerarm_l"), TEXT("hand_l")}, {TEXT("lowerarm_r"), TEXT("hand_r")}
    };
    FPhysAssetCreateParams Params;
    Params.bCreateConstraints = false;
    TArray<FString> Added;
    Asset->UpdateBodySetupIndexMap();
    for (const auto& Segment : Segments)
    {
        if (Asset->FindBodyIndex(Segment.Key) != INDEX_NONE ||
            Ref.FindBoneIndex(Segment.Key) == INDEX_NONE || Ref.FindBoneIndex(Segment.Value) == INDEX_NONE)
        {
            continue;
        }
        const FMatrix Bone = Mesh->GetComposedRefPoseMatrix(Segment.Key);
        const FVector Start = Bone.GetOrigin();
        const FVector End = Mesh->GetComposedRefPoseMatrix(Segment.Value).GetOrigin();
        const double Length = FVector::Distance(Start, End);
        if (Length < 10.)
        {
            continue;
        }
        const FVector Axis = (End - Start) / Length;
        TArray<double> Radii;
        for (uint32 Index = 0; Index < Vertices.GetNumVertices(); ++Index)
        {
            const FVector Offset = FVector(Vertices.VertexPosition(Index)) - Start;
            const double Along = FVector::DotProduct(Offset, Axis);
            const double Across = (Offset - Axis * Along).Length();
            if (Along > .28 * Length && Along < .72 * Length && Across < .32 * Length)
            {
                Radii.Add(Across);
            }
        }
        if (Radii.Num() < 12)
        {
            continue;
        }
        Radii.Sort();
        const double Radius = Radii[Radii.Num() / 2];
        const int32 Index = FPhysicsAssetUtils::CreateNewBody(Asset, Segment.Key, Params);
        if (!Asset->SkeletalBodySetups.IsValidIndex(Index))
        {
            continue;
        }
        FKSphylElem Capsule;
        Capsule.Radius = Radius;
        Capsule.Length = FMath::Max(0., .94 * Length - 2. * Radius);
        Capsule.Center = Bone.InverseTransformPosition(Start + Axis * (.5 * Length));
        Capsule.Rotation = FRotationMatrix::MakeFromZ(Bone.InverseTransformVector(Axis).GetSafeNormal()).Rotator();
        USkeletalBodySetup* Body = Asset->SkeletalBodySetups[Index];
        Body->AggGeom.SphylElems.Add(Capsule);
        Body->InvalidatePhysicsData();
        Added.Add(FString::Printf(TEXT("%s:%.2f"), *Segment.Key.ToString(), Radius));
    }
    Asset->UpdateBodySetupIndexMap();
    Asset->UpdateBoundsBodiesArray();
    Asset->MarkPackageDirty();
    return FString::Printf(TEXT("total=%d added=%s"), Asset->SkeletalBodySetups.Num(), *FString::Join(Added, TEXT(",")));
}

FString UNPC02MeshProbeLibrary::ExportClothParticles(UChaosClothComponent* Cloth, const FString& FilePath, bool bExportReference)
{
    if (!Cloth || !Cloth->GetClothSimulationProxy())
    {
        return TEXT("error: Chaos simulation proxy unavailable");
    }
    Cloth->WaitForExistingParallelClothSimulation_GameThread();
    const auto& Proxy = *Cloth->GetClothSimulationProxy();
    const auto& Outputs = Proxy.GetCurrentSimulationData_AnyThread();
    FString Text;
    int32 Count = 0;
    const UChaosClothAssetBase* Asset = Cloth->GetAsset();
    if (!Asset || Asset->GetNumClothSimulationModels() != 1)
    {
        return TEXT("error: diagnostic expects a one-piece outfit");
    }
    const UPhysicsAsset* Physics = Asset->GetPhysicsAssetForModel(0);
    Text.Appendf(TEXT("# physics=%s colliders=%d\n"),
        Physics ? *Physics->GetPathName() : TEXT("none"), Physics ? Physics->SkeletalBodySetups.Num() : 0);
    if (Physics)
    {
        TArray<FString> Bones;
        for (const USkeletalBodySetup* Body : Physics->SkeletalBodySetups)
        {
            Bones.Add(Body->BoneName.ToString());
        }
        Text.Appendf(TEXT("# bones=%s\n"), *FString::Join(Bones, TEXT(",")));
    }
    const auto& Collections = Asset->GetCollections(0);
    for (const auto& Output : Outputs)
    {
        const FClothSimulData& Data = Output.Value;
        if (!Collections.IsValidIndex(Data.LODIndex))
        {
            return TEXT("error: simulation LOD has no collection");
        }
        const UE::Chaos::ClothAsset::FCollectionClothConstFacade Collection(Collections[Data.LODIndex]);
        if (Data.Positions.Num() != Collection.GetNumSimVertices3D())
        {
            return TEXT("error: simulation points and collection topology differ");
        }
        Text.Appendf(TEXT("# piece=%d lod=%d\n"), Output.Key, Data.LODIndex);
        for (const FVector3f& P : Data.Positions)
        {
            const FVector Point = Data.Transform.TransformPosition(FVector(P)) / 100.;
            Text.Appendf(TEXT("v %.8f %.8f %.8f\n"), Point.X, -Point.Y, Point.Z);
        }
        for (const FIntVector3& Face : Collection.GetSimIndices3D())
        {
            Text.Appendf(TEXT("f %d %d %d\n"), Count + Face.X + 1, Count + Face.Z + 1, Count + Face.Y + 1);
        }
        if (bExportReference)
        {
            TArray<FMatrix44f> Matrices;
            Cloth->CacheRefToLocalMatrices(Matrices);
            const FTransform Transform = Cloth->GetComponentTransform();
            const auto Bind = Collection.GetSimPosition3D();
            const auto Bones = Collection.GetSimBoneIndices();
            const auto Weights = Collection.GetSimBoneWeights();
            for (int32 Index = 0; Index < Bind.Num(); ++Index)
            {
                FVector3f Posed(ForceInitToZero);
                if (Bones[Index].Num() != Weights[Index].Num())
                {
                    return TEXT("error: invalid simulation weights");
                }
                for (int32 Slot = 0; Slot < Bones[Index].Num(); ++Slot)
                {
                    const int32 Bone = Bones[Index][Slot];
                    if (!Matrices.IsValidIndex(Bone))
                    {
                        return TEXT("error: invalid simulation bone index");
                    }
                    Posed += FVector3f(Matrices[Bone].TransformPosition(Bind[Index])) * Weights[Index][Slot];
                }
                const FVector Rest = Transform.TransformPosition(FVector(Bind[Index])) / 100.;
                const FVector Rig = Transform.TransformPosition(FVector(Posed)) / 100.;
                Text.Appendf(TEXT("# bind %.8f %.8f %.8f rig %.8f %.8f %.8f\n"),
                    Rest.X, -Rest.Y, Rest.Z, Rig.X, -Rig.Y, Rig.Z);
            }
        }
        Count += Data.Positions.Num();
    }
    if (!FFileHelper::SaveStringToFile(Text, *FilePath, FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM))
    {
        return TEXT("error: could not save Chaos particles");
    }
    return FString::Printf(TEXT("positions=%d dynamic=%d kinematic=%d iterations=%d substeps=%d time_ms=%.6f"),
        Count, Proxy.GetNumDynamicParticles(), Proxy.GetNumKinematicParticles(),
        Proxy.GetNumIterations(), Proxy.GetNumSubsteps(), Proxy.GetSimulationTime());
}


FString UNPC02MeshProbeLibrary::SetSimpleClothCollisions(UChaosClothComponent* Cloth, bool bEnabled)
{
    UChaosClothAssetInteractor* Interactor = Cloth ? Cloth->GetClothOutfitInteractor() : nullptr;
    if (!Interactor)
    {
        return TEXT("error: no simulation interactor");
    }
    const FName Property(TEXT("EnableSimpleColliders"));
    const TArray<FName> Names = Interactor->GetAllPropertyNames(0);
    if (!Names.Contains(Property))
    {
        TArray<FString> Available;
        for (FName Name : Names)
        {
            if (Name.ToString().Contains(TEXT("Collid")))
            {
                Available.Add(Name.ToString());
            }
        }
        return TEXT("error: EnableSimpleColliders unavailable, found ") + FString::Join(Available, TEXT(", "));
    }
    Interactor->SetIntPropertyValue(Property, 0, bEnabled ? 1 : 0);
    return FString::Printf(TEXT("enabled=%d"), Interactor->GetIntPropertyValue(Property, 0, -1));
}
