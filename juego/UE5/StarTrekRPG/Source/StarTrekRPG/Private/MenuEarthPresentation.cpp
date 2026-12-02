#include "MenuEarthPresentation.h"

#include "Camera/CameraActor.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/PlayerController.h"
#include "Materials/MaterialInterface.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "TimerManager.h"

DEFINE_LOG_CATEGORY_STATIC(LogMenuEarth, Log, All);

namespace
{
const FName SurfaceTag(TEXT("MenuEarth.Surface"));
const FName CloudsTag(TEXT("MenuEarth.Clouds"));
const FName DiagnosticTag(TEXT("MenuEarth.Diagnostic"));
// The approved OBJ import places lower V (north) on local -Y, with +U eastward.
const FVector GeographicNorth(0.0, -1.0, 0.0);

double AdvancePhase(double Phase, double Rate, double Seconds)
{
    return FMath::Fmod(Phase + Rate * Seconds, 360.0);
}

FQuat Spin(double Phase, const FQuat& AtRest)
{
    return AtRest * FQuat(GeographicNorth, FMath::DegreesToRadians(Phase));
}
}

#if WITH_DEV_AUTOMATION_TESTS
#include "Misc/AutomationTest.h"

void StartMenuEarthEvidence(UMenuEarthRotationComponent& Rotation);

IMPLEMENT_SIMPLE_AUTOMATION_TEST(FMenuEarthRotationMathTest, "StarTrek.Menu.Earth.RotationMath",
    EAutomationTestFlags::ClientContext | EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter)

bool FMenuEarthRotationMathTest::RunTest(const FString& Parameters)
{
    const FQuat AtRest = FRotator(0.0, 263.0, 0.0).Quaternion();
    TestTrue(TEXT("East moves the prime meridian toward increasing U"),
        Spin(90.0, FQuat::Identity).RotateVector(FVector::ForwardVector).Equals(FVector::UpVector));
    TestTrue(TEXT("The geographic pole remains fixed"),
        Spin(123.0, FQuat::Identity).RotateVector(GeographicNorth).Equals(GeographicNorth));
    for (const int32 FPS : {30, 60, 144})
    {
        double Surface = 0.0;
        double Clouds = 0.0;
        const float Delta = 1.0f / FPS;
        for (int32 Frame = 0; Frame < 1200 * FPS; ++Frame)
        {
            Surface = AdvancePhase(Surface, 0.3, Delta);
            Clouds = AdvancePhase(Clouds, 0.333333, Delta);
        }
        TestTrue(FString::Printf(TEXT("%d fps surface returns to rest after 1200 scene seconds"), FPS),
            Spin(Surface, AtRest).Equals(AtRest, 1.e-6));
        TestTrue(FString::Printf(TEXT("%d fps clouds lead the surface by 39.9996 degrees"), FPS),
            FMath::IsNearlyEqual(Clouds, 39.9996, 1.e-4));
    }
    for (const double Rate : {0.3, -0.3, 0.333333, -0.333333})
    {
        const double Before = FMath::Sign(Rate) * 359.999;
        const double After = AdvancePhase(Before, Rate, 1.0 / 60.0);
        const FVector A = Spin(Before, AtRest).RotateVector(FVector::ForwardVector);
        const FVector B = Spin(After, AtRest).RotateVector(FVector::ForwardVector);
        TestTrue(TEXT("Orientation is continuous across the wrap in either direction"),
            FMath::IsNearlyEqual((A - B).Size(), 2.0 * FMath::Sin(FMath::DegreesToRadians(
                FMath::Abs(Rate) / 120.0)), 1.e-10));
    }
    return true;
}
#endif

UMenuEarthRotationComponent::UMenuEarthRotationComponent()
{
    PrimaryComponentTick.bCanEverTick = true;
    PrimaryComponentTick.bStartWithTickEnabled = false;
}

void UMenuEarthRotationComponent::BeginPlay()
{
    Super::BeginPlay();

    TInlineComponentArray<UStaticMeshComponent*> Layers(GetOwner());
    for (UStaticMeshComponent* Layer : Layers)
    {
        if (Layer->ComponentHasTag(SurfaceTag))
        {
            Surface = Layer;
        }
        if (Layer->ComponentHasTag(CloudsTag))
        {
            Clouds = Layer;
        }
    }

    if (!Surface || !Clouds || Surface == Clouds ||
        Surface->GetAttachParent() != Clouds->GetAttachParent() ||
        Surface->Mobility != EComponentMobility::Movable || Clouds->Mobility != EComponentMobility::Movable)
    {
        UE_LOG(LogMenuEarth, Error, TEXT("Menu Earth needs distinct movable Surface and Clouds with the same parent."));
        return;
    }

    SurfaceAtRest = Surface->GetRelativeRotation().Quaternion();
    CloudsAtRest = Clouds->GetRelativeRotation().Quaternion();
    SetAmbientMotionEnabled(bMotionEnabled && !FParse::Param(FCommandLine::Get(), TEXT("MenuEarthReducedMotion")));

    if (FParse::Param(FCommandLine::Get(), TEXT("MenuEarthDiagnostic")))
    {
        GetWorld()->GetTimerManager().SetTimerForNextTick(FTimerDelegate::CreateWeakLambda(this, [this]
        {
            APlayerController* Controller = GetWorld()->GetFirstPlayerController();
            for (TActorIterator<ACameraActor> Camera(GetWorld()); Controller && Camera; ++Camera)
            {
                if (Camera->ActorHasTag(DiagnosticTag))
                {
                    Controller->SetViewTarget(*Camera);
                    break;
                }
            }
        }));
    }

#if WITH_DEV_AUTOMATION_TESTS
    StartMenuEarthEvidence(*this);
#endif
}

void UMenuEarthRotationComponent::SetAmbientMotionEnabled(bool bEnabled)
{
    bMotionEnabled = bEnabled;
    SetComponentTickEnabled(bEnabled && Surface && Clouds);
}

void UMenuEarthRotationComponent::TickComponent(float DeltaTime, ELevelTick TickType,
    FActorComponentTickFunction* TickFunction)
{
    Super::TickComponent(DeltaTime, TickType, TickFunction);

    const double Sign = Direction == EMenuEarthSpinDirection::Eastward ? 1.0 : -1.0;
    SurfacePhase = AdvancePhase(SurfacePhase, Sign * FMath::Max(0.0, SurfaceDegreesPerSecond), DeltaTime);
    CloudPhase = AdvancePhase(CloudPhase, Sign * FMath::Max(0.0, CloudDegreesPerSecond), DeltaTime);
    Surface->SetRelativeRotation(Spin(SurfacePhase, SurfaceAtRest));
    Clouds->SetRelativeRotation(Spin(CloudPhase, CloudsAtRest));
}

AMenuEarthSky::AMenuEarthSky()
{
    Dome = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Dome"));
    SetRootComponent(Dome);
    Dome->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    Dome->SetGenerateOverlapEvents(false);
    Dome->SetCastShadow(false);
    Dome->bReceivesDecals = false;
    Dome->bAffectDynamicIndirectLighting = false;
    Dome->bAffectDistanceFieldLighting = false;
    Dome->bVisibleInRayTracing = false;
    Dome->SetMobility(EComponentMobility::Static);
}

void AMenuEarthSky::BeginPlay()
{
    Super::BeginPlay();

    EMenuEarthSkyVariant Selected = Variant;
    FString Override;
    if (FParse::Value(FCommandLine::Get(), TEXT("MenuEarthSky="), Override))
    {
        if (Override.Equals(TEXT("Stars"), ESearchCase::IgnoreCase))
        {
            Selected = EMenuEarthSkyVariant::Stars;
        }
        else if (Override.Equals(TEXT("MilkyWay"), ESearchCase::IgnoreCase))
        {
            Selected = EMenuEarthSkyVariant::MilkyWay;
        }
        else if (Override.Equals(TEXT("NASA"), ESearchCase::IgnoreCase))
        {
            Selected = EMenuEarthSkyVariant::NASA;
        }
        else
        {
            UE_LOG(LogMenuEarth, Warning, TEXT("Unknown sky variant '%s'. Using the level default."), *Override);
        }
    }

    const TSoftObjectPtr<UMaterialInterface>* Material = &MilkyWayMaterial;
    switch (Selected)
    {
    case EMenuEarthSkyVariant::Stars:
        Material = &StarsMaterial;
        break;
    case EMenuEarthSkyVariant::NASA:
        Material = &NASAMaterial;
        break;
    default:
        break;
    }

    if (UMaterialInterface* Loaded = Material->LoadSynchronous())
    {
        Dome->SetMaterial(0, Loaded);
        Dome->SetVisibility(true);
        UE_LOG(LogMenuEarth, Display, TEXT("Active sky material: %s"), *Loaded->GetPathName());
    }
    else
    {
        Dome->SetVisibility(false);
        UE_LOG(LogMenuEarth, Warning, TEXT("Cannot load sky material %s"), *Material->ToString());
    }
}
