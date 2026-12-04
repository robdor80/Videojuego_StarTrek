#pragma once

#include "Kismet/BlueprintFunctionLibrary.h"
#include "NPC02MeshProbeLibrary.generated.h"

class USkinnedMeshComponent;
class UTextureRenderTarget2D;

UCLASS()
class UNPC02MeshProbeLibrary : public UBlueprintFunctionLibrary
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static FString ExportSkinning(USkinnedMeshComponent* Component, const FString& Directory, const FString& Tag);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool QueueGPUCapture(USkinnedMeshComponent* Component, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static bool SaveDepth(UTextureRenderTarget2D* Target, const FString& FilePath);

    UFUNCTION(BlueprintCallable, Category = "NPC02|Diagnostics")
    static void ReregisterPreviewComponent(USkinnedMeshComponent* Component);
};
