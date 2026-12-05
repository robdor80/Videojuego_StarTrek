#pragma once

#include "Kismet/BlueprintFunctionLibrary.h"
#include "NPC02MeshProbeLibrary.generated.h"

class USkinnedMeshComponent;
class USkeletalMeshComponent;
class UTextureRenderTarget2D;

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

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool QueueGPUCapture(USkinnedMeshComponent* Component, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool SaveDepth(UTextureRenderTarget2D* Target, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static void ReregisterPreviewComponent(USkinnedMeshComponent* Component);
};
