#pragma once

#include "Dataflow/DataflowNode.h"
#include "GeometryCollection/ManagedArrayCollection.h"
#include "NPC02ClothNodes.generated.h"

USTRUCT()
struct FNPC02PostTransferNode : public FDataflowNode
{
    GENERATED_BODY()
    DATAFLOW_NODE_DEFINE_INTERNAL(FNPC02PostTransferNode, "NPC02PostTransfer", "Cloth", "NPC02 render weight diagnostic")

public:
    FNPC02PostTransferNode(const UE::Dataflow::FNodeParameters& Params, FGuid Guid = FGuid::NewGuid());

    UPROPERTY(Meta=(DataflowInput, DataflowOutput, DataflowPassthrough="Collection"))
    FManagedArrayCollection Collection;

    UPROPERTY(EditAnywhere, Category="NPC02")
    FString PatchJson;

    virtual void Evaluate(UE::Dataflow::FContext& Context, const FDataflowOutput* Out) const override;
};

USTRUCT()
struct FNPC02AxillaMapNode : public FDataflowNode
{
    GENERATED_BODY()
    DATAFLOW_NODE_DEFINE_INTERNAL(FNPC02AxillaMapNode, "NPC02AxillaMap", "Cloth", "NPC02 localized simulation mask")

public:
    FNPC02AxillaMapNode(const UE::Dataflow::FNodeParameters& Params, FGuid Guid = FGuid::NewGuid());

    UPROPERTY(Meta=(DataflowInput, DataflowOutput, DataflowPassthrough="Collection"))
    FManagedArrayCollection Collection;

    virtual void Evaluate(UE::Dataflow::FContext& Context, const FDataflowOutput* Out) const override;
};
