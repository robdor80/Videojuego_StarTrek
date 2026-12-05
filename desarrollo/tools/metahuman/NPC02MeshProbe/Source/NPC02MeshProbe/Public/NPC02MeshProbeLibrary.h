#pragma once

#include "Kismet/BlueprintFunctionLibrary.h"
#include "NPC02MeshProbeLibrary.generated.h"

class USkinnedMeshComponent;
class USkeletalMeshComponent;
class UTextureRenderTarget2D;
class UChaosClothAsset;

UCLASS()
class UNPC02MeshProbeLibrary : public UBlueprintFunctionLibrary
{
    GENERATED_BODY()

public:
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

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool QueueGPUCapture(USkinnedMeshComponent* Component, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool SaveDepth(UTextureRenderTarget2D* Target, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static void ReregisterPreviewComponent(USkinnedMeshComponent* Component);
};
