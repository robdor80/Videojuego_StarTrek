#include "CoreMinimal.h"

#if WITH_DEV_AUTOMATION_TESTS
#include "MenuEarthPresentation.h"

#include "Camera/CameraActor.h"
#include "Components/StaticMeshComponent.h"
#include "Containers/Ticker.h"
#include "Engine/Engine.h"
#include "Engine/GameViewportClient.h"
#include "Engine/Texture2D.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/PlayerController.h"
#include "HAL/FileManager.h"
#include "Materials/MaterialInterface.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "Misc/Paths.h"
#include "RHIStats.h"
#include "UnrealClient.h"
#include "UObject/UObjectIterator.h"

DEFINE_LOG_CATEGORY_STATIC(LogMenuEarthEvidence, Log, All);

namespace
{
struct FEvidenceRun
{
    TWeakObjectPtr<UMenuEarthRotationComponent> Rotation;
    FString Output;
    FName CameraTag;
    bool bSequence = false;
    int32 Shot = 0;
    double StartTime = 0;

    bool SelectCamera(UWorld& World)
    {
        APlayerController* Controller = World.GetFirstPlayerController();
        for (TActorIterator<ACameraActor> Camera(&World); Controller && Camera; ++Camera)
        {
            if (Camera->ActorHasTag(CameraTag))
            {
                Controller->SetViewTarget(*Camera);
                CameraTag = NAME_None;
                return true;
            }
        }
        UE_LOG(LogMenuEarthEvidence, Error, TEXT("Missing evidence camera %s."), *CameraTag.ToString());
        FPlatformMisc::RequestExitWithStatus(false, 1);
        return false;
    }

    FString ShotFile(int32 Index) const
    {
        return FPaths::Combine(Output, FString::Printf(TEXT("frame-%02d.png"), Index));
    }

    bool Tick()
    {
        if (!Rotation.IsValid() || !GEngine || !GEngine->GameViewport ||
            !GEngine->GameViewport->Viewport)
        {
            return false;
        }

        const double Elapsed = FPlatformTime::Seconds() - StartTime;
        if (!CameraTag.IsNone() && !SelectCamera(*Rotation->GetWorld()))
        {
            return false;
        }
        if (Elapsed > 90.0)
        {
            UE_LOG(LogMenuEarthEvidence, Error, TEXT("Timed out waiting for the runtime capture."));
            FPlatformMisc::RequestExitWithStatus(false, 1);
            return false;
        }
        const double Times[] = {2.0, 17.0, 32.0};
        const int32 Count = bSequence ? UE_ARRAY_COUNT(Times) : 1;
        if (Shot == Count)
        {
            if (FScreenshotRequest::IsScreenshotRequested())
            {
                return true;
            }
            FPlatformMisc::RequestExitWithStatus(false, IFileManager::Get().FileExists(*ShotFile(Shot - 1)) ? 0 : 1);
            return false;
        }
        if (Elapsed < Times[Shot] || FScreenshotRequest::IsScreenshotRequested())
        {
            return true;
        }

        const FIntPoint Size = GEngine->GameViewport->Viewport->GetSizeXY();
        if (Size != FIntPoint(2560, 1600))
        {
            UE_LOG(LogMenuEarthEvidence, Error, TEXT("Unexpected runtime viewport %dx%d"), Size.X, Size.Y);
            FPlatformMisc::RequestExitWithStatus(false, 1);
            return false;
        }

        FString SkyTextures;
        int32 ReadySkyTextures = 0;
        for (TObjectIterator<UTexture2D> It; It; ++It)
        {
            if (It->GetName().StartsWith(TEXT("T_MenuSky_")))
            {
                const int32 Mips = It->GetNumResidentMips();
                SkyTextures += FString::Printf(TEXT(" %s(%d mips resident)"), *It->GetName(), Mips);
                ReadySkyTextures += Mips == 14 ? 1 : 0;
            }
        }
        // A cold uncooked EXR can still have a placeholder while UE builds BC6H.
        if (ReadySkyTextures != 1)
        {
            return true;
        }

        UWorld* World = Rotation->GetWorld();
        const APlayerController* Controller = World->GetFirstPlayerController();
        const AActor* ViewTarget = Controller ? Controller->GetViewTarget() : nullptr;
        FString Layers;
        TInlineComponentArray<UStaticMeshComponent*> Meshes(Rotation->GetOwner());
        for (const UStaticMeshComponent* Mesh : Meshes)
        {
            Layers += FString::Printf(TEXT(" %s pitch=%.9f material=%s"), *Mesh->GetName(),
                Mesh->GetRelativeRotation().Pitch, *GetNameSafe(Mesh->GetMaterial(0)));
        }
        UE_LOG(LogMenuEarthEvidence, Display,
            TEXT("Capture %d: wall=%.4f scene=%.4f view=%s pos=%s rot=%s draws=%d primitives=%d layers:%s sky:%s"),
            Shot, Elapsed, World->GetTimeSeconds(), *GetNameSafe(ViewTarget),
            ViewTarget ? *ViewTarget->GetActorLocation().ToString() : TEXT("-"),
            ViewTarget ? *ViewTarget->GetActorRotation().ToString() : TEXT("-"),
            GNumDrawCallsRHI[0], GNumPrimitivesDrawnRHI[0], *Layers, *SkyTextures);
        FScreenshotRequest::RequestScreenshot(ShotFile(Shot), false, false);
        ++Shot;
        return true;
    }
};
}

void StartMenuEarthEvidence(UMenuEarthRotationComponent& Rotation)
{
    FString Output;
    if (!FParse::Value(FCommandLine::Get(), TEXT("MenuEarthEvidence="), Output) || Output.IsEmpty())
    {
        return;
    }
    const auto Run = MakeShared<FEvidenceRun>();
    Run->Rotation = &Rotation;
    Run->Output = FPaths::ConvertRelativePathToFull(Output);
    FString View;
    if (FParse::Value(FCommandLine::Get(), TEXT("MenuEarthEvidenceView="), View) && !View.IsEmpty())
    {
        Run->CameraTag = FName(*(FString(TEXT("MenuEarth.Evidence.")) + View));
    }
    Run->bSequence = FParse::Param(FCommandLine::Get(), TEXT("MenuEarthSequence"));
    Run->StartTime = FPlatformTime::Seconds();
    IFileManager::Get().MakeDirectory(*Run->Output, true);
    FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([Run](float)
    {
        return Run->Tick();
    }));
}
#endif
