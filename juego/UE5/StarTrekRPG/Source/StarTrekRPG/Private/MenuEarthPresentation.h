#pragma once

#include "Components/ActorComponent.h"
#include "GameFramework/Actor.h"
#include "MenuEarthPresentation.generated.h"

class UMaterialInterface;
class UStaticMeshComponent;

UENUM(BlueprintType)
enum class EMenuEarthSpinDirection : uint8
{
    Eastward,
    Westward
};

UCLASS(ClassGroup=(Menu), meta=(BlueprintSpawnableComponent))
class UMenuEarthRotationComponent : public UActorComponent
{
    GENERATED_BODY()

public:
    UMenuEarthRotationComponent();

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category="Planetary Motion", meta=(ClampMin="0"))
    double SurfaceDegreesPerSecond = 0.3;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category="Planetary Motion", meta=(ClampMin="0"))
    double CloudDegreesPerSecond = 0.333333;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category="Planetary Motion")
    EMenuEarthSpinDirection Direction = EMenuEarthSpinDirection::Eastward;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category="Planetary Motion")
    bool bMotionEnabled = true;

    UFUNCTION(BlueprintCallable, Category="Planetary Motion")
    void SetAmbientMotionEnabled(bool bEnabled);

    virtual void TickComponent(float DeltaTime, ELevelTick TickType,
        FActorComponentTickFunction* TickFunction) override;

protected:
    virtual void BeginPlay() override;

private:
    UPROPERTY(Transient)
    TObjectPtr<UStaticMeshComponent> Surface;

    UPROPERTY(Transient)
    TObjectPtr<UStaticMeshComponent> Clouds;

    FQuat SurfaceAtRest = FQuat::Identity;
    FQuat CloudsAtRest = FQuat::Identity;
    double SurfacePhase = 0.0;
    double CloudPhase = 0.0;
};

UENUM(BlueprintType)
enum class EMenuEarthSkyVariant : uint8
{
    Stars,
    MilkyWay,
    NASA
};

UCLASS()
class AMenuEarthSky : public AActor
{
    GENERATED_BODY()

public:
    AMenuEarthSky();

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Space")
    TObjectPtr<UStaticMeshComponent> Dome;

    UPROPERTY(EditAnywhere, Category="Space")
    EMenuEarthSkyVariant Variant = EMenuEarthSkyVariant::MilkyWay;

    UPROPERTY(EditAnywhere, Category="Space")
    TSoftObjectPtr<UMaterialInterface> StarsMaterial;

    UPROPERTY(EditAnywhere, Category="Space")
    TSoftObjectPtr<UMaterialInterface> MilkyWayMaterial;

    UPROPERTY(EditAnywhere, Category="Space")
    TSoftObjectPtr<UMaterialInterface> NASAMaterial;

protected:
    virtual void BeginPlay() override;
};
