using UnrealBuildTool;

public class NPC02MeshProbe : ModuleRules
{
    public NPC02MeshProbe(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
        PublicDependencyModuleNames.AddRange(new[] { "Core", "CoreUObject", "Engine" });
        PrivateDependencyModuleNames.AddRange(new[] { "RenderCore", "Json", "ChaosClothAsset", "ChaosClothAssetEngine", "Chaos", "DataflowCore", "DataflowEngine", "DataflowEditor",
            "PhysicsUtilities", "ClothingSystemRuntimeInterface", "MetaHumanCharacter",
            "MetaHumanCharacterPalette", "MetaHumanDefaultEditorPipeline" });
    }
}
