#include "NPC02MeshProbeLibrary.h"
#include "NPC02ClothNodes.h"
#include "Dataflow/DataflowNodeFactory.h"
#include "Engine/Texture2D.h"
#include "Item/MetaHumanOutfitEditorPipeline.h"
#include "MetaHumanWardrobeItem.h"

#include "Animation/MeshDeformerGeometryReadback.h"
#include "Components/SkinnedMeshComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Engine/TextureRenderTarget2D.h"
#include "Engine/World.h"
#include "Misc/FileHelper.h"
#include "TextureResource.h"
#include "Misc/Paths.h"
#include "Modules/ModuleManager.h"
#include "Rendering/SkeletalMeshRenderData.h"
#include "SkeletalRenderPublic.h"

namespace
{
TArray<uint32> VisibleIndices(USkinnedMeshComponent& Component, int32 LODIndex, const FSkeletalMeshLODRenderData& LOD)
{
    TArray<uint32> Indices;
    const FRawStaticIndexBuffer16or32Interface* Buffer = LOD.MultiSizeIndexContainer.GetIndexBuffer();
    if (!Buffer)
    {
        return Indices;
    }

    for (const FSkelMeshRenderSection& Section : LOD.RenderSections)
    {
        if (Section.bDisabled || !Component.IsMaterialSectionShown(Section.MaterialIndex, LODIndex))
        {
            continue;
        }
        for (uint32 Index = Section.BaseIndex; Index < Section.BaseIndex + 3 * Section.NumTriangles; ++Index)
        {
            Indices.Add(Buffer->Get(Index));
        }
    }
    return Indices;
}

bool WriteOBJ(const TArray<FVector3f>& Points, const TArray<uint32>& Indices, const FTransform& Transform, const FString& Path)
{
    if (Points.IsEmpty() || Indices.IsEmpty() || Indices.Num() % 3 != 0)
    {
        return false;
    }

    FString Text;
    Text.Reserve(Points.Num() * 48 + Indices.Num() * 10);
    for (const FVector3f& Point : Points)
    {
        const FVector World = Transform.TransformPosition(FVector(Point)) / 100.0;
        Text.Appendf(TEXT("v %.8f %.8f %.8f\n"), World.X, -World.Y, World.Z);
    }

    for (int32 Index = 0; Index < Indices.Num(); Index += 3)
    {
        if (Indices[Index] >= uint32(Points.Num()) || Indices[Index + 1] >= uint32(Points.Num())
            || Indices[Index + 2] >= uint32(Points.Num()))
        {
            return false;
        }
        Text.Appendf(TEXT("f %u %u %u\n"), Indices[Index] + 1, Indices[Index + 2] + 1, Indices[Index + 1] + 1);
    }
    return FFileHelper::SaveStringToFile(Text, *Path, FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM);
}
}

bool UNPC02MeshProbeLibrary::SetBodyHiddenFaceMap(UMetaHumanWardrobeItem* Wardrobe, UTexture2D* Texture)
{
    if (!Wardrobe)
    {
        return false;
    }
    const auto* Pipeline = Cast<UMetaHumanOutfitEditorPipeline>(Wardrobe->GetEditorPipeline());
    if (!Pipeline)
    {
        return false;
    }
    auto* EditorPipeline = const_cast<UMetaHumanOutfitEditorPipeline*>(Pipeline);
    EditorPipeline->Modify();
    auto& Map = EditorPipeline->BodyHiddenFaceMapTexture;
    Map.Texture = Texture;
    Map.Settings = {};
    Wardrobe->MarkPackageDirty();
    return true;
}

FString UNPC02MeshProbeLibrary::GetWardrobeOutfitPath(const UMetaHumanWardrobeItem* Wardrobe)
{
    return Wardrobe && Cast<UMetaHumanOutfitEditorPipeline>(Wardrobe->GetEditorPipeline())
        ? Wardrobe->PrincipalAsset.ToString()
        : FString();
}

bool UNPC02MeshProbeLibrary::ExportRenderUV0(USkinnedMeshComponent* Component, const FString& FilePath)
{
    if (!Component)
    {
        return false;
    }
    const FSkeletalMeshRenderData* RenderData = Component->GetSkeletalMeshRenderData();
    const int32 LODIndex = Component->GetPredictedLODLevel();
    if (!RenderData || !RenderData->LODRenderData.IsValidIndex(LODIndex))
    {
        return false;
    }
    const auto& Buffer = RenderData->LODRenderData[LODIndex].StaticVertexBuffers.StaticMeshVertexBuffer;
    if (Buffer.GetNumTexCoords() == 0)
    {
        return false;
    }
    FString Text;
    Text.Reserve(Buffer.GetNumVertices() * 26);
    for (uint32 Index = 0; Index < Buffer.GetNumVertices(); ++Index)
    {
        const FVector2f UV = Buffer.GetVertexUV(Index, 0);
        // Match Blender's convention. PNG rows are emitted starting at the top.
        Text.Appendf(TEXT("%.9g %.9g\n"), UV.X, 1.0f - UV.Y);
    }
    return FFileHelper::SaveStringToFile(Text, *FilePath, FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM);
}

FString UNPC02MeshProbeLibrary::ExportSkinning(USkinnedMeshComponent* Component, const FString& Directory, const FString& Tag)
{
    if (!Component || !Component->IsRegistered() || !Component->GetMeshObject())
    {
        return TEXT("error: render object unavailable");
    }
    const FSkeletalMeshRenderData* RenderData = Component->GetSkeletalMeshRenderData();
    const int32 LODIndex = Component->GetPredictedLODLevel();
    if (!RenderData || !RenderData->LODRenderData.IsValidIndex(LODIndex))
    {
        return TEXT("error: LOD unavailable");
    }
    const FSkeletalMeshLODRenderData& LOD = RenderData->LODRenderData[LODIndex];
    const TArray<uint32> Indices = VisibleIndices(*Component, LODIndex, LOD);
    const FTransform Transform = Component->GetComponentTransform();
    const auto& Buffer = LOD.StaticVertexBuffers.PositionVertexBuffer;
    TArray<FVector3f> BindPoints;
    BindPoints.Reserve(Buffer.GetNumVertices());
    for (uint32 Index = 0; Index < Buffer.GetNumVertices(); ++Index)
    {
        BindPoints.Add(Buffer.VertexPosition(Index));
    }

    TArray<FFinalSkinVertex> SkinVertices;
    Component->GetCPUSkinnedVertices(SkinVertices, LODIndex);
    if (SkinVertices.Num() != BindPoints.Num())
    {
        return TEXT("error: CPU and render vertex counts differ");
    }
    TArray<FVector3f> PosedPoints;
    PosedPoints.Reserve(SkinVertices.Num());
    for (const FFinalSkinVertex& Vertex : SkinVertices)
    {
        PosedPoints.Add(Vertex.Position);
    }

    const FString Root = FPaths::Combine(Directory, Tag);
    if (!WriteOBJ(BindPoints, Indices, Transform, Root + TEXT("_bind.obj"))
        || !WriteOBJ(PosedPoints, Indices, Transform, Root + TEXT("_skin.obj")))
    {
        return TEXT("error: failed to write geometry");
    }
    return FString::Printf(TEXT("lod=%d vertices=%d triangles=%d bone_frame=%u deformer=%d transform=%s"),
        LODIndex, PosedPoints.Num(), Indices.Num() / 3, Component->GetCurrentBoneTransformFrame(),
        Component->GetMeshDeformerInstanceForLOD(LODIndex) != nullptr, *Transform.ToString());
}

bool UNPC02MeshProbeLibrary::EvaluatePreviewAnimation(USkeletalMeshComponent* Body, float TimeSeconds)
{
    if (!Body || !Body->IsRegistered() || !Body->GetSingleNodeInstance())
    {
        return false;
    }
    Body->SetPosition(TimeSeconds, false);
    Body->TickAnimation(0.0f, false);
    Body->RefreshBoneTransforms();
    Body->RefreshFollowerComponents();
    Body->MarkRenderDynamicDataDirty();
    for (const TWeakObjectPtr<USkinnedMeshComponent>& Entry : Body->GetFollowerPoseComponents())
    {
        if (USkinnedMeshComponent* Follower = Entry.Get(); Follower && Follower->IsRegistered())
        {
            Follower->RefreshBoneTransforms();
            Follower->MarkRenderDynamicDataDirty();
        }
    }
    Body->GetWorld()->SendAllEndOfFrameUpdates();
    return true;
}

FString UNPC02MeshProbeLibrary::ExportMatrixSkinning(USkinnedMeshComponent* Component, const FString& Directory, const FString& Tag, bool bExportBasis)
{
    if (!Component || !Component->IsRegistered() || !Component->GetMeshObject())
    {
        return TEXT("error: render object unavailable");
    }
    const FSkeletalMeshRenderData* RenderData = Component->GetSkeletalMeshRenderData();
    const int32 LODIndex = Component->GetPredictedLODLevel();
    if (!RenderData || !RenderData->LODRenderData.IsValidIndex(LODIndex))
    {
        return TEXT("error: LOD unavailable");
    }
    const FSkinWeightVertexBuffer* Weights = Component->GetSkinWeightBuffer(LODIndex);
    if (!Weights)
    {
        return TEXT("error: skin weights unavailable");
    }
    const FSkeletalMeshLODRenderData& LOD = RenderData->LODRenderData[LODIndex];
    TArray<FMatrix44f> RefToLocal;
    Component->CacheRefToLocalMatrices(RefToLocal);
    if (RefToLocal.IsEmpty())
    {
        return TEXT("error: skinning matrices unavailable");
    }
    TArray<FVector3f> Points;
    USkinnedMeshComponent::ComputeSkinnedPositions(Component, Points, RefToLocal, LOD, *Weights);
    const TArray<uint32> Indices = VisibleIndices(*Component, LODIndex, LOD);
    if (!WriteOBJ(Points, Indices, Component->GetComponentTransform(), FPaths::Combine(Directory, Tag + TEXT("_matrix.obj"))))
    {
        return TEXT("error: failed to write matrix skinning");
    }
    float MaxDisplacementCm = 0.0f;
    const auto& Buffer = LOD.StaticVertexBuffers.PositionVertexBuffer;
    if (bExportBasis)
    {
        const FTransform Transform = Component->GetComponentTransform();
        TArray<FVector3f> BindPoints;
        BindPoints.Reserve(Points.Num());
        for (int32 Index = 0; Index < Points.Num(); ++Index)
        {
            BindPoints.Add(Buffer.VertexPosition(Index));
        }
        const FString Root = FPaths::Combine(Directory, Tag);
        if (!WriteOBJ(BindPoints, Indices, Transform, Root + TEXT("_bind.obj")))
        {
            return TEXT("error: failed to write bind geometry");
        }

        // Translate the input to each bone by one centimetre along a common
        // OBJ axis. Reusing the engine evaluation preserves section bone maps
        // and weight normalization. Subtracting the pose gives the linear map.
        const FVector Axes[] = {FVector(1, 0, 0), FVector(0, -1, 0), FVector(0, 0, 1)};
        TArray<FVector3f> Shifted[3];
        for (int32 Axis = 0; Axis < 3; ++Axis)
        {
            const FVector3f Step(Transform.InverseTransformVector(Axes[Axis]));
            TArray<FMatrix44f> ShiftedMatrices = RefToLocal;
            for (FMatrix44f& Bone : ShiftedMatrices)
            {
                Bone.SetOrigin(Bone.GetOrigin() + FVector3f(Bone.TransformVector(Step)));
            }
            USkinnedMeshComponent::ComputeSkinnedPositions(Component, Shifted[Axis], ShiftedMatrices, LOD, *Weights);
        }
        FString Basis;
        Basis.Reserve(Points.Num() * 110);
        for (int32 Index = 0; Index < Points.Num(); ++Index)
        {
            for (int32 Axis = 0; Axis < 3; ++Axis)
            {
                const FVector Delta = Transform.TransformVector(FVector(Shifted[Axis][Index] - Points[Index]));
                Basis.Appendf(TEXT("%.8f %.8f %.8f%c"), Delta.X, -Delta.Y, Delta.Z, Axis == 2 ? '\n' : ' ');
            }
        }
        if (!FFileHelper::SaveStringToFile(Basis, *(Root + TEXT("_basis.txt")), FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM))
        {
            return TEXT("error: failed to write skinning basis");
        }
    }
    for (int32 Index = 0; Index < Points.Num(); ++Index)
    {
        MaxDisplacementCm = FMath::Max(MaxDisplacementCm, FVector3f::Distance(Points[Index], Buffer.VertexPosition(Index)));
    }
    return FString::Printf(TEXT("lod=%d vertices=%d bones=%d leader_map=%d max_bind_delta_cm=%.6f"),
        LODIndex, Points.Num(), RefToLocal.Num(), Component->GetLeaderBoneMap().Num(), MaxDisplacementCm);
}

bool UNPC02MeshProbeLibrary::QueueGPUCapture(USkinnedMeshComponent* Component, const FString& FilePath)
{
    if (!Component || !Component->GetMeshObject())
    {
        return false;
    }
    const FSkeletalMeshRenderData* RenderData = Component->GetSkeletalMeshRenderData();
    const int32 LODIndex = Component->GetPredictedLODLevel();
    if (!RenderData || !RenderData->LODRenderData.IsValidIndex(LODIndex)
        || !Component->GetMeshDeformerInstanceForLOD(LODIndex))
    {
        return false;
    }
    TArray<uint32> Indices = VisibleIndices(*Component, LODIndex, RenderData->LODRenderData[LODIndex]);
    const FTransform Transform = Component->GetComponentTransform();
    auto Request = MakeUnique<FMeshDeformerGeometryReadbackRequest>();
    Request->bMeshDescriptionHandled = true;
    Request->VertexDataArraysCallback_AnyThread =
        [Indices = MoveTemp(Indices), LODIndex, Transform, FilePath](const FMeshDeformerGeometryReadbackVertexDataArrays& Data)
        {
            if (Data.LODIndex == LODIndex)
            {
                WriteOBJ(Data.Positions, Indices, Transform, FilePath);
            }
        };
    return Component->RequestReadbackRenderGeometry(MoveTemp(Request));
}

bool UNPC02MeshProbeLibrary::SaveDepth(UTextureRenderTarget2D* Target, const FString& FilePath)
{
    if (!Target)
    {
        return false;
    }
    FTextureRenderTargetResource* Resource = Target->GameThread_GetRenderTargetResource();
    if (!Resource)
    {
        return false;
    }
    TArray<FLinearColor> Pixels;
    FReadSurfaceDataFlags Flags(RCM_MinMax);
    Flags.SetLinearToGamma(false);
    if (!Resource->ReadLinearColorPixels(Pixels, Flags))
    {
        return false;
    }

    TArray<float> Depth;
    Depth.Reserve(Pixels.Num());
    for (const FLinearColor& Pixel : Pixels)
    {
        Depth.Add(Pixel.R);
    }
    return FFileHelper::SaveArrayToFile(
        TArrayView<const uint8>(reinterpret_cast<const uint8*>(Depth.GetData()), Depth.Num() * sizeof(float)),
        *FilePath);
}

void UNPC02MeshProbeLibrary::ReregisterPreviewComponent(USkinnedMeshComponent* Component)
{
    if (Component && Component->IsRegistered())
    {
        Component->ReregisterComponent();
    }
}

class FNPC02MeshProbeModule : public FDefaultModuleImpl
{
public:
    void StartupModule() override
    {
        UE::Dataflow::FNodeFactory::RegisterNodeFromType<FNPC02PostTransferNode>();
        UE::Dataflow::FNodeFactory::RegisterNodeFromType<FNPC02AxillaMapNode>();
    }
};

IMPLEMENT_MODULE(FNPC02MeshProbeModule, NPC02MeshProbe)
