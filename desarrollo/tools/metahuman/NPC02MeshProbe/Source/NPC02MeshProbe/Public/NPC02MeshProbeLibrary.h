#pragma once

#include "Kismet/BlueprintFunctionLibrary.h"
#include "NPC02MeshProbeLibrary.generated.h"

class USkinnedMeshComponent;
class USkeletalMeshComponent;
class UTextureRenderTarget2D;
class UChaosClothAsset;
class UChaosClothComponent;
class UDataflow;
class UPhysicsAsset;
class USkeletalMesh;
class UMetaHumanWardrobeItem;
class UTexture2D;

UCLASS()
class UNPC02MeshProbeLibrary : public UBlueprintFunctionLibrary
{
    GENERATED_BODY()

public:
    /** Assign or clear the native body mask on an Outfit Wardrobe Item. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Wardrobe")
    static bool SetBodyHiddenFaceMap(UMetaHumanWardrobeItem* Wardrobe, UTexture2D* Texture);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Wardrobe")
    static FString GetWardrobeOutfitPath(const UMetaHumanWardrobeItem* Wardrobe);

    /** Export UV0 in the same render vertex order as ExportMatrixSkinning. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool ExportRenderUV0(USkinnedMeshComponent* Component, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ExportSkinning(USkinnedMeshComponent* Component, const FString& Directory, const FString& Tag);

    /** Evaluate single-node playback and invalidate follower render data in editor. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool EvaluatePreviewAnimation(USkeletalMeshComponent* Body, float TimeSeconds);

    /** Evaluate skinning matrices without switching the component's render path. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ExportMatrixSkinning(USkinnedMeshComponent* Component, const FString& Directory, const FString& Tag, bool bExportBasis = false);

    /** Export the effective weight buffer, bone maps and evaluated skinning transforms. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ExportWeightEvidence(USkinnedMeshComponent* Component, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ExportClothSourceWeights(const UChaosClothAsset* Asset, const FString& FilePath);

    /** Apply indexed, normalized weights to a duplicated Basic Cloth Asset. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ApplyClothSourceWeights(UChaosClothAsset* Asset, const FString& FilePath);

    /** Use a copied resize graph on a copied character pipeline for a diagnostic comparison. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString SetDiagnosticResizeGraph(UObject* EditorPipeline, UObject* ResizeGraph);


    /** Insert an editor-only probe after the stock resize graph weight transfer. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString InsertPostTransferProbe(UDataflow* Graph, const FString& PatchJson);

    /** Generate a native collision asset fitted to the relevant bones without editing the body mesh. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static UPhysicsAsset* CreateClothProbeColliders(USkeletalMesh* Mesh, const FString& PackagePath);

    /** Fit missing arm capsules in an existing diagnostic PhysicsAsset. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString AddClothProbeArmColliders(UPhysicsAsset* Asset, USkeletalMesh* Mesh);

    /** Wait for Chaos and export its particle positions and proxy counters. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ExportClothParticles(UChaosClothComponent* Cloth, const FString& FilePath, bool bExportReference = false);

    /** Toggle the native capsule collision property for a paired diagnostic. */
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString SetSimpleClothCollisions(UChaosClothComponent* Cloth, bool bEnabled);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool QueueGPUCapture(USkinnedMeshComponent* Component, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool SaveDepth(UTextureRenderTarget2D* Target, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static void ReregisterPreviewComponent(USkinnedMeshComponent* Component);
};
