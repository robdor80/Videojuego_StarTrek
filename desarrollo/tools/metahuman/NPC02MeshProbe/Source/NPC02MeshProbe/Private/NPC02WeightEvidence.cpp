#include "NPC02MeshProbeLibrary.h"

#include "ChaosClothAsset/ClothAsset.h"
#include "ChaosClothAsset/CollectionClothFacade.h"
#include "Components/SkinnedMeshComponent.h"
#include "Dom/JsonObject.h"
#include "GeometryCollection/ManagedArrayCollection.h"
#include "GPUSkinPublicDefs.h"
#include "Misc/FileHelper.h"
#include "Policies/CondensedJsonPrintPolicy.h"
#include "Rendering/SkeletalMeshRenderData.h"
#include "Serialization/JsonSerializer.h"
#include "UObject/UnrealType.h"

namespace
{
using FWeightWriter = TJsonWriter<TCHAR, TCondensedJsonPrintPolicy<TCHAR>>;

void Position(FWeightWriter& Writer, const FVector& P)
{
    Writer.WriteValue(P.X / 100.);
    Writer.WriteValue(-P.Y / 100.);
    Writer.WriteValue(P.Z / 100.);
}

void Skeleton(FWeightWriter& Writer, const FReferenceSkeleton& Ref)
{
    Writer.WriteArrayStart(TEXT("bones"));
    for (int32 Index = 0; Index < Ref.GetNum(); ++Index)
    {
        Writer.WriteArrayStart();
        Writer.WriteValue(Ref.GetBoneName(Index).ToString());
        Writer.WriteValue(Ref.GetParentIndex(Index));
        Writer.WriteArrayEnd();
    }
    Writer.WriteArrayEnd();
}

FString SaveWeights(const TSharedRef<FWeightWriter>& Writer, const FString& Text, const FString& Path, int32 Count)
{
    Writer->Close();
    return FFileHelper::SaveStringToFile(Text, *Path, FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM)
        ? FString::Printf(TEXT("vertices=%d"), Count) : TEXT("error: could not write weights");
}
}

FString UNPC02MeshProbeLibrary::ExportWeightEvidence(USkinnedMeshComponent* Component, const FString& FilePath)
{
    if (!Component || !Component->IsRegistered() || !Component->GetSkinnedAsset())
    {
        return TEXT("error: missing skinned asset");
    }
    const int32 LODIndex = Component->GetPredictedLODLevel();
    const FSkeletalMeshRenderData* Render = Component->GetSkeletalMeshRenderData();
    const FSkinWeightVertexBuffer* Weights = Component->GetSkinWeightBuffer(LODIndex);
    if (!Render || !Render->LODRenderData.IsValidIndex(LODIndex) || !Weights)
    {
        return TEXT("error: invalid render LOD or weight buffer");
    }
    const FSkeletalMeshLODRenderData& LOD = Render->LODRenderData[LODIndex];
    const uint32 Count = LOD.StaticVertexBuffers.PositionVertexBuffer.GetNumVertices();
    const FReferenceSkeleton& Ref = Component->GetSkinnedAsset()->GetRefSkeleton();
    TArray<FMatrix44f> Matrices;
    Component->CacheRefToLocalMatrices(Matrices);
    if (Weights->GetNumVertices() != Count || Matrices.Num() != Ref.GetNum())
    {
        return TEXT("error: render, weights and skeleton disagree");
    }

    const FTransform ComponentToWorld = Component->GetComponentTransform();
    FString Text;
    const auto Writer = TJsonWriterFactory<TCHAR, TCondensedJsonPrintPolicy<TCHAR>>::Create(&Text);
    Writer->WriteObjectStart();
    Writer->WriteValue(TEXT("lod"), LODIndex);
    Writer->WriteValue(TEXT("weight_unit"), 65535);
    Skeleton(*Writer, Ref);
    Writer->WriteArrayStart(TEXT("matrix_samples"));
    // An affine map in the OBJ coordinate frame. Store its value at the
    // origin and at the three unit points, in metres.
    const FVector Basis[] = {FVector::ZeroVector, FVector(100, 0, 0), FVector(0, -100, 0), FVector(0, 0, 100)};
    for (const FMatrix44f& Matrix : Matrices)
    {
        Writer->WriteArrayStart();
        for (const FVector& Point : Basis)
        {
            const FVector3f Local(ComponentToWorld.InverseTransformPosition(Point));
            Position(*Writer, ComponentToWorld.TransformPosition(FVector(FVector3f(Matrix.TransformPosition(Local)))));
        }
        Writer->WriteArrayEnd();
    }
    Writer->WriteArrayEnd();

    Writer->WriteArrayStart(TEXT("sections"));
    for (const FSkelMeshRenderSection& Section : LOD.RenderSections)
    {
        Writer->WriteArrayStart();
        Writer->WriteValue(Section.BaseVertexIndex);
        Writer->WriteValue(Section.NumVertices);
        for (const FBoneIndexType Bone : Section.BoneMap)
        {
            Writer->WriteValue(Bone);
        }
        Writer->WriteArrayEnd();
    }
    Writer->WriteArrayEnd();

    Writer->WriteArrayStart(TEXT("vertices"));
    for (uint32 Index = 0; Index < Count; ++Index)
    {
        int32 SectionIndex, LocalIndex;
        LOD.GetSectionFromVertexIndex(Index, SectionIndex, LocalIndex);
        if (!LOD.RenderSections.IsValidIndex(SectionIndex))
        {
            return TEXT("error: invalid vertex section");
        }
        const auto& BoneMap = LOD.RenderSections[SectionIndex].BoneMap;
        uint32 Offset, Influences;
        Weights->GetVertexInfluenceOffsetCount(Index, Offset, Influences);
        Writer->WriteArrayStart();
        Position(*Writer, ComponentToWorld.TransformPosition(FVector(LOD.StaticVertexBuffers.PositionVertexBuffer.VertexPosition(Index))));
        Writer->WriteValue(SectionIndex);
        for (uint32 Slot = 0; Slot < Influences; ++Slot)
        {
            const uint32 Weight = Weights->GetBoneWeight(Index, Slot);
            if (Weight == 0)
            {
                continue;
            }
            const uint32 BoneIndex = Weights->GetBoneIndex(Index, Slot);
            if (!BoneMap.IsValidIndex(BoneIndex) || !Matrices.IsValidIndex(BoneMap[BoneIndex]))
            {
                return TEXT("error: invalid section bone index");
            }
            Writer->WriteValue(BoneIndex);
            Writer->WriteValue(Weight);
        }
        Writer->WriteArrayEnd();
    }
    Writer->WriteArrayEnd();
    Writer->WriteObjectEnd();
    return SaveWeights(Writer, Text, FilePath, Count);
}

FString UNPC02MeshProbeLibrary::ExportClothSourceWeights(const UChaosClothAsset* Asset, const FString& FilePath)
{
    if (!Asset || Asset->GetClothCollections().Num() != 1)
    {
        return TEXT("error: expected one source cloth LOD");
    }
    const UE::Chaos::ClothAsset::FCollectionClothConstFacade Cloth(Asset->GetClothCollections()[0]);
    if (!Cloth.IsValid())
    {
        return TEXT("error: invalid cloth collection");
    }
    const auto Positions = Cloth.GetRenderPosition();
    const auto Indices = Cloth.GetRenderBoneIndices();
    const auto Weights = Cloth.GetRenderBoneWeights();
    FString Text;
    const auto Writer = TJsonWriterFactory<TCHAR, TCondensedJsonPrintPolicy<TCHAR>>::Create(&Text);
    Writer->WriteObjectStart();
    Writer->WriteValue(TEXT("sim_vertices"), Cloth.GetNumSimVertices3D());
    Skeleton(*Writer, Asset->GetRefSkeleton());
    Writer->WriteArrayStart(TEXT("vertices"));
    for (int32 Index = 0; Index < Positions.Num(); ++Index)
    {
        Writer->WriteArrayStart();
        Position(*Writer, FVector(Positions[Index]));
        for (int32 Slot = 0; Slot < Indices[Index].Num(); ++Slot)
        {
            Writer->WriteValue(Indices[Index][Slot]);
            Writer->WriteValue(Weights[Index][Slot]);
        }
        Writer->WriteArrayEnd();
    }
    Writer->WriteArrayEnd();
    Writer->WriteArrayStart(TEXT("faces"));
    for (const FIntVector3& Face : Cloth.GetRenderIndices())
    {
        Writer->WriteArrayStart();
        Writer->WriteValue(Face.X);
        Writer->WriteValue(Face.Z);
        Writer->WriteValue(Face.Y);
        Writer->WriteArrayEnd();
    }
    Writer->WriteArrayEnd();
    Writer->WriteObjectEnd();
    return SaveWeights(Writer, Text, FilePath, Positions.Num());
}

FString UNPC02MeshProbeLibrary::ApplyClothSourceWeights(UChaosClothAsset* Asset, const FString& FilePath)
{
    if (!Asset || !Asset->GetPathName().StartsWith(TEXT("/Game/NPC02_RI01/")))
    {
        return TEXT("error: duplicate the cloth into /Game/NPC02_RI01 before editing");
    }
    const auto& Source = static_cast<const UChaosClothAsset&>(*Asset).GetClothCollections();
    FString Text;
    TSharedPtr<FJsonObject> Document;
    const TArray<TSharedPtr<FJsonValue>>* Edits = nullptr;
    if (Source.Num() != 1 || !FFileHelper::LoadFileToString(Text, *FilePath) ||
        !FJsonSerializer::Deserialize(TJsonReaderFactory<>::Create(Text), Document) ||
        !Document || !Document->TryGetArrayField(TEXT("edits"), Edits) || Edits->IsEmpty())
    {
        return TEXT("error: missing patch or expected one source LOD");
    }

    auto Collection = MakeShared<FManagedArrayCollection>(*Source[0]);
    UE::Chaos::ClothAsset::FCollectionClothFacade Cloth(Collection);
    const auto Positions = Cloth.GetRenderPosition();
    auto Indices = Cloth.GetRenderBoneIndices();
    auto Weights = Cloth.GetRenderBoneWeights();
    const FReferenceSkeleton& Ref = Asset->GetRefSkeleton();
    TSet<int32> Edited;
    for (const auto& Edit : *Edits)
    {
        const auto& Object = Edit->AsObject();
        int32 Vertex;
        const TArray<TSharedPtr<FJsonValue>>* Point = nullptr;
        const TSharedPtr<FJsonObject>* BoneWeights = nullptr;
        if (!Object || !Object->TryGetNumberField(TEXT("vertex"), Vertex) || !Positions.IsValidIndex(Vertex) ||
            Edited.Contains(Vertex) || !Object->TryGetArrayField(TEXT("position"), Point) || Point->Num() != 3 ||
            !Object->TryGetObjectField(TEXT("weights"), BoneWeights))
        {
            return TEXT("error: invalid or repeated vertex edit");
        }
        const FVector3f Expected((*Point)[0]->AsNumber() * 100., -(*Point)[1]->AsNumber() * 100., (*Point)[2]->AsNumber() * 100.);
        if (FVector3f::Distance(Expected, Positions[Vertex]) >= 0.001f)
        {
            return TEXT("error: source vertex does not match patch");
        }
        TMap<int32, float> NewWeights;
        double Sum = 0;
        for (const auto& Pair : (*BoneWeights)->Values)
        {
            const int32 Index = Ref.FindBoneIndex(FName(*Pair.Key));
            const double Weight = Pair.Value->AsNumber();
            if (Index == INDEX_NONE || !FMath::IsFinite(Weight) || Weight <= 0 || Weight > 1)
            {
                return TEXT("error: invalid bone name or weight");
            }
            NewWeights.Add(Index, Weight);
            Sum += Weight;
        }
        if (NewWeights.Num() > MAX_TOTAL_INFLUENCES || FMath::Abs(Sum - 1.) > 1.e-5)
        {
            return TEXT("error: non-normalized weights or too many influences");
        }
        Indices[Vertex].Reset();
        Weights[Vertex].Reset();
        NewWeights.KeySort(TLess<int32>());
        for (const auto& Pair : NewWeights)
        {
            Indices[Vertex].Add(Pair.Key);
            Weights[Vertex].Add(Pair.Value);
        }
        Edited.Add(Vertex);
    }

    TArray<TSharedRef<const FManagedArrayCollection>> NewCollections;
    NewCollections.Add(Collection);
    FText Error;
    Asset->Build(NewCollections, nullptr, &Error);
    if (!Error.IsEmpty())
    {
        return TEXT("error: ") + Error.ToString();
    }
    Asset->SetClothCollections(MoveTemp(NewCollections));
    Asset->MarkPackageDirty();
    return FString::Printf(TEXT("vertices=%d"), Edited.Num());
}

FString UNPC02MeshProbeLibrary::SetDiagnosticResizeGraph(UObject* EditorPipeline, UObject* ResizeGraph)
{
    const auto IsDiagnosticCopy = [](const UObject* Object)
    {
        return Object && (Object->GetPathName().StartsWith(TEXT("/Game/NPC02_RI01/")) ||
            Object->GetPathName().StartsWith(TEXT("/Game/NPC02_RI02/")));
    };
    if (!IsDiagnosticCopy(EditorPipeline) || !IsDiagnosticCopy(ResizeGraph))
    {
        return TEXT("error: diagnostic pipeline and graph must be copies");
    }
    const FStructProperty* Costume = FindFProperty<FStructProperty>(EditorPipeline->GetClass(), TEXT("CostumeProperties"));
    const FObjectPropertyBase* Graph = Costume
        ? FindFProperty<FObjectPropertyBase>(Costume->Struct, TEXT("OutfitResizeDataflowAsset")) : nullptr;
    if (!Graph || !ResizeGraph->IsA(Graph->PropertyClass))
    {
        return TEXT("error: native editor pipeline has no compatible resize graph property");
    }
    void* Settings = Costume->ContainerPtrToValuePtr<void>(EditorPipeline);
    Graph->SetObjectPropertyValue_InContainer(Settings, ResizeGraph);
    return ResizeGraph->GetPathName();
}
