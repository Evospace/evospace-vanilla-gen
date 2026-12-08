import zlib

from Common import *
from OresGen import ore_types

BIG_PROP_WPO_DISTANCE = 8000
SMALL_PROP_WPO_DISTANCE = 4000

variation_helper = [
	"", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22"
]

def sea_floor_variants(indices):
	return {
		"Names": ["SeaPlant" + variation_helper[i] for i in indices],
		"Meshes": ["/Game/Props/SeaPlant/SeaPlant" + variation_helper[i] for i in indices],
	}

def variation_name(prop, variation):
	if "Names" in prop:
		return prop["Names"][variation]
	return prop["Name"] + variation_helper[variation]

props = [
	{
		"Name": "Cactus",
		"ScaleMin": .5,
		"ScaleMax": 2,
		"Variations": 2,
		"ProjectToTerrainPower": 1,
		"IsBig": False,
		"Drops": "Organics",
		"Count": 30,
		"AdditiveElevation": 0,
		"BreakEffect": "/Game/EffectActors/CactusBreakEffect.CactusBreakEffect_C"
	},
	{
		"Name":"Dandaleon",
		"ScaleMin": 2,
		"ScaleMax": 4,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"IsBig": False,
		"RangeMul": 1,
		"AdditiveElevation": 0
	},
	{
		"Name": "Fern",
		"ScaleMin": 4,
		"ScaleMax": 6,
		"Variations": 3,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 2,
		"IsBig": False,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"SurfaceHeightMin": 0
	},
	{
		"Name": "LongGrass",
		"ScaleMin": 3.5,
		"ScaleMax": 4,
		"Variations": 4,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"IsBig": False,
		"RangeMul": 1,
		"SurfaceHeightMin": 0,
		"HighDetailShadow": True,
		"Image": "T_TerrainGrass",
	},
	{
		"Name": "YellowGrass",
		"ScaleMin": 3.1,
		"ScaleMax": 3.8,
		"Variations": 2,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"IsBig": False,
		"RangeMul": 1,
		"SurfaceHeightMin": 0,
		"HighDetailShadow": True,
		"Image": "T_TerrainGrass",
	},
	{
		"Name": "SeaPlant",
		**sea_floor_variants([7, 8, 9, 10, 11]),
		"ScaleMin": 1.2,
		"ScaleMax": 2.4,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 10,
		"IsBig": False,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"SurfaceHeightMax": 0,
		"TopHeightMax": 0,
		"HighDetailShadow": True
	},
	{
		"Name": "SeaCoral",
		**sea_floor_variants([0, 1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16]),
		"ItemFrom": "SeaPlant",
		"ScaleMin": 1.1,
		"ScaleMax": 2.2,
		"ProjectToTerrainPower": 0.4,
		"Drops": "Organics",
		"Count": 10,
		"HitsToBreak": 2,
		"IsBig": False,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"SurfaceHeightMax": 0,
		"TopHeightMax": -1.5,
		"HighDetailShadow": True
	},
	{
		"Name": "SeaRock",
		**sea_floor_variants([17, 18, 19, 20, 21]),
		"ItemFrom": "Rock",
		"ScaleMin": 0.5,
		"ScaleMax": 1.2,
		"ProjectToTerrainPower": 0.6,
		"Drops": "StoneSurface",
		"Count": 20,
		"HitsToBreak": 8,
		"HitYield": 3,
		"IsBig": True,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"SurfaceHeightMax": 0,
		"TopHeightMax": -1.5,
		"HighDetailShadow": True,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
	},
	{
		"Name": "SeaGrass",
		"ScaleMin": 1,
		"ScaleMax": 2.2,
		"Variations": 5,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 1,
		"IsBig": False,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"SurfaceHeightMax": 0,
		"TopHeightMax": 0,
		"HighDetailShadow": True,
		"Image": "T_TerrainGrass",
	},
	{
		"Name": "TallGrass",
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 2,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 1,
		"IsBig": False,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"SurfaceHeightMin": 0,
		"HighDetailShadow": True,
		"Image": "T_TerrainGrass",
	},
	{
		"Name": "Broadleaf",
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 3,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"IsBig": True,
		"GuardsGround": True,
		"Drops": "Log",
		"Count": 25,
		"HitsToBreak": 10,
		"DamageEffect": "/Game/EffectActors/TreeDamageEffect.TreeDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/TreeBreakEffect.TreeBreakEffect_C"
	},
	{
		"Name": "BroadleafSmall",
		"Meshes": [
			"/Game/Props/Broadleaf/Broadleaf",
			"/Game/Props/Broadleaf/Broadleaf1",
			"/Game/Props/Broadleaf/Broadleaf2",
		],
		"ItemFrom": "Broadleaf",
		"ScaleMin": 0.5,
		"ScaleMax": 1.1,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"IsBig": True,
		"GuardsGround": True,
		"Drops": "Log",
		"Count": 8,
		"HitsToBreak": 5,
		"DamageEffect": "/Game/EffectActors/TreeDamageEffect.TreeDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/TreeBreakEffect.TreeBreakEffect_C"
	},
	{
		"Name": "Shrub",
		"ScaleMin": 1.5,
		"ScaleMax": 2.5,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"IsBig": True,
		"Drops": "Log",
		"Count": 1,
		"RangeMul": 1,
		"TimeMul": 1
	},
	{
		"Name": "Rock",
		"ScaleMin": .6,
		"ScaleMax": 3,
		"Variations": 2,
		"ProjectToTerrainPower": 1,
		"IsBig": True,
		"Drops": "StoneSurface",
		"Count": 20,
		"AdditiveElevation": 0,
		"HitsToBreak": 8,
		"HitYield": 3,
		"HighDetailShadow": True,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
		"Image": "T_TerrainRock",
	},
	{
		"Name": "Pine",
		"ScaleMin": .6,
		"ScaleMax": 1.4,
		"Variations": 3,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"IsBig": True,
		"GuardsGround": True,
		"Drops": "Log",
		"Count": 20,
		"HitsToBreak": 8,
		"DamageEffect": "/Game/EffectActors/TreeDamageEffect.TreeDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/TreeBreakEffect.TreeBreakEffect_C"
	},
	{
		"Name": "SnowyPine",
		"ScaleMin": .6,
		"ScaleMax": 1.2,
		"Variations": 3,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"IsBig": True,
		"GuardsGround": True,
		"Drops": "Log",
		"Count": 20,
		"HitsToBreak": 8,
		"DamageEffect": "/Game/EffectActors/TreeDamageEffect.TreeDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/TreeBreakEffect.TreeBreakEffect_C"
	},
	{
		"Name": "Conifer",
		"ScaleMin": .6,
		"ScaleMax": 1.4,
		"Variations": 2,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"IsBig": True,
		"GuardsGround": True,
		"Drops": "Log",
		"Count": 20,
		"HitsToBreak": 8,
		"DamageEffect": "/Game/EffectActors/TreeDamageEffect.TreeDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/TreeBreakEffect.TreeBreakEffect_C"
	},
	{
		"Name": "Palm",
		"ScaleMin": .6,
		"ScaleMax": 1.3,
		"Variations": 2,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"IsBig": True,
		"GuardsGround": True,
		"Drops": "Log",
		"Count": 10,
		"HitsToBreak": 4,
		"DamageEffect": "/Game/EffectActors/TreeDamageEffect.TreeDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/TreeBreakEffect.TreeBreakEffect_C"
	},
	{
		"Name": "Rogoz",
		"ScaleMin": 2,
		"ScaleMax": 3,
		"Variations": 5,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"IsBig": False,
		"Count": 1,
		"RangeMul": 0.7,
		"SurfaceHeightMin": -1,
		"SurfaceHeightMax": 0,
		"HighDetailShadow": True
	},{
		"Name": "Lily", 
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 1,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 0.7,
		"AdditiveElevation": -40,
		"Floating": True,
		"IsBig": False,
		"HighDetailShadow": True
	},{
		"Name": "LilyFlower",
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 2,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 0.7,
		"AdditiveElevation": -40,
		"Floating": True,
		"IsBig": False,
	},{
		"Name": "Shroom",
		"ScaleMin": 1,
		"ScaleMax": 2,
		"Variations": 4,
		"ProjectToTerrainPower": 0,
		"SurfaceHeightMin": 0,
		"Drops": "Organics",
		"Count": 10,
		"RangeMul": 1,
		"IsBig": False,
		"HighDetailShadow": True
	},{
		"Name": "YellowFlower",
		"ScaleMin": 1,
		"ScaleMax": 2,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"HighDetailShadow": True
	},{
		"Name": "RedFlower",
		"ScaleMin": 1,
		"ScaleMax": 2,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"HighDetailShadow": True
	},{
		"Name": "WhiteFlower",
		"ScaleMin": 1,
		"ScaleMax": 2,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"HighDetailShadow": True
	},{
		"Name": "BigBush",
		"ScaleMin": 1.5,
		"ScaleMax": 3,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"SurfaceHeightMin": 0,
		"IsBig": False,
		"Drops": "Log",
		"Count": 1,
		"AdditiveElevation": 0,
		"RangeMul": 1,
		"HitsToBreak": 2,
	},{
		"Name": "SmallRock",
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": "StoneSurface",
		"Count": 2,
		"HitsToBreak": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"Image": "T_TerrainRock",
	},{
		"Name": "SmallVolcanicRock",
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": "StoneSurface",
		"Count": 2,
		"HitsToBreak": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"Image": "T_TerrainRock",
	},{
		"Name": "DryGrass",
		"ScaleMin": 1,
		"ScaleMax": 2,
		"Variations": 2,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"HighDetailShadow": True,
		"Image": "T_TerrainGrass",
	},{
		"Name": "VolcanicRock",
		"ScaleMin": .5,
		"ScaleMax": 1,
		"Variations": 4,
		"ProjectToTerrainPower": 1,
		"Drops": "BasaltSurface",
		"IsBig": True,
		"AdditiveElevation": 0,
		"Count": 20,
		"HitsToBreak": 15,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
		"Image": "T_TerrainRock",
	},{
		"Name": "SnowyRock",
		"ScaleMin": .5,
		"ScaleMax": 1,
		"Variations": 4,
		"ProjectToTerrainPower": 1,
		"Drops": "BasaltSurface",
		"RangeMul": 1,
		"IsBig": True,
		"AdditiveElevation": 0,
		"Count": 20,
		"HitsToBreak": 8,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
		"Image": "T_TerrainRock",
	},{
		"Name": "SnowyGrass",
		"ScaleMin": 2,
		"ScaleMax": 4,
		"Variations": 3,
		"ProjectToTerrainPower": 1,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
		"HighDetailShadow": True,
		"Image": "T_TerrainGrass",
	},{
		"Name": "SteamStream",
		"ScaleMin": 2,
		"ScaleMax": 4,
		"Variations": 1,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 1,
		"AdditiveElevation": 0,
		"IsBig": False,
	},{
		"Name": "FloatingIce", 
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 2,
		"ProjectToTerrainPower": 0,
		"Drops": "Organics",
		"Count": 1,
		"RangeMul": 0.7,
		"AdditiveElevation": 0,
		"Floating": True,
		"IsBig": False,
		"HighDetailShadow": True
	},{
		"Name": "CanyonRock",
		"ScaleMin": 1,
		"ScaleMax": 3,
		"Variations": 2,
		"ProjectToTerrainPower": 1,
		"Drops": "StoneSurface",
		"Count": 2,
		"HitsToBreak": 1,
		"RangeMul": 1,
		"AdditiveElevation": -20,
		"Count": 10,
		"HitsToBreak": 4,
		"IsBig": False,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"Image": "T_TerrainRock",
	}
]

deposit_kits = ["Ruby", "Cinnabar", "Malachite", "Thorianite", "Magnetite", "Pyroplatite", "Chalcopyrite", "Pyrite", "Coal", "Bauxite"]

deposit_models = {
	ore: {
		"Meshes": ["/Game/Props/" + ore + "Cluster/SM_" + ore + "Deposit"],
		"Satellites": [ore + "Shard" + variation_helper[v] for v in range(5)],
		"SatelliteCount": 36,
		"Rubble": [ore + "Rubble" + variation_helper[v] for v in range(4)],
		"RubbleCount": 56,
	}
	for ore in deposit_kits
}

for ore in ore_types:
	props.append({
		"Name": ore["Name"] + "Cluster",
		"ScaleMin": 2,
		"ScaleMax": 2,
		"Variations": 1,
		"ProjectToTerrainPower": 1,
		"Drops": ore["Drops"],
		"Count": 1,
		"RangeMul": 8,
		"AdditiveElevation": 0,
		"IsBig": True,
		"Image": "T_Error",
		"HitsToBreak": -1,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
		"Image": "T_TerrainCluster",
		**deposit_models.get(ore["Name"], {}),
	})

ore_drops = {ore["Name"]: ore["Drops"] for ore in ore_types}
for ore in deposit_kits:
	props.append({
		"Name": ore + "Shard",
		"Meshes": ["/Game/Props/" + ore + "Cluster/SM_" + ore + "Shard" + str(v + 1) for v in range(5)],
		"Variations": 5,
		"ItemFrom": ore + "Cluster",
		"ScaleMin": 0.8,
		"ScaleMax": 1.25,
		"ProjectToTerrainPower": 0.6,
		"Drops": ore_drops[ore],
		"Count": 3,
		"HitsToBreak": 3,
		"HitYield": 3,
		"RangeMul": 3,
		"IsBig": True,
		"GuardsGround": True,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
	})
	props.append({
		"Name": ore + "Rubble",
		"Meshes": ["/Game/Props/" + ore + "Cluster/SM_" + ore + "Rubble" + str(v + 1) for v in range(4)],
		"Variations": 4,
		"ItemFrom": ore + "Cluster",
		"ScaleMin": 1.0,
		"ScaleMax": 1.6,
		"ProjectToTerrainPower": 0.8,
		"Drops": ore_drops[ore],
		"Count": 2,
		"HitsToBreak": 2,
		"HitYield": 3,
		"RangeMul": 2,
		"IsBig": True,
		"GuardsGround": True,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
	})

props.append({
	"Name": "OilCluster",
	"ScaleMin": 2,
	"ScaleMax": 2,
	"Variations": 1,
	"ProjectToTerrainPower": 1,
	"Drops": "RawOil",
	"Count": 1,
	"Minable": False,
	"RangeMul": 8,
	"AdditiveElevation": 0,
	"IsBig": True,
	"Image": "T_Error",
	"HitsToBreak": -1,
	"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
	"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
	"Image": "T_TerrainCluster",
})

props.append({
	"Name": "Bush",
	"Meshes": [
		"/Game/NaturePackage/Meshes/flora/bush01",
		"/Game/NaturePackage/Meshes/flora/bush02",
		"/Game/NaturePackage/Meshes/flora/bush03",
		"/Game/NaturePackage/Meshes/flora/bush04",
	],
	"ScaleMin": 0.5,
	"ScaleMax": 0.9,
	"ProjectToTerrainPower": 1,
	"SurfaceHeightMin": 0,
	"IsBig": True,
	"Drops": "Log",
	"Count": 1,
	"RangeMul": 1,
	"TimeMul": 1,
	"Image": "T_Shrub",
})

props.append({
	"Name": "Moss",
	"Meshes": [
		"/Game/NaturePackage/Meshes/flora/moss01",
		"/Game/NaturePackage/Meshes/flora/moss02",
		"/Game/NaturePackage/Meshes/flora/moss03",
	],
	"ScaleMin": 0.6,
	"ScaleMax": 1.0,
	"ProjectToTerrainPower": 1,
	"SurfaceHeightMin": 0,
	"IsBig": False,
	"Drops": "Organics",
	"Count": 1,
	"RangeMul": 1,
	"AdditiveElevation": 0,
	"Image": "T_TerrainGrass",
})

ruin_hits = 2 * [x for x in props if x["Name"] == "Rock"][0]["HitsToBreak"]

ruin_designs = {
	"AncientGate": "AncientGate",
	"AncientAltar": "AncientAltar",
	"AncientStele": "AncientStele",
	"AncientPillar": "AncientPillar",
	"AncientPillarBroken": "AncientPillar",
	"AncientPillarStump": "AncientPillar",
	"AncientPillarFallen": "AncientPillar",
}

for name, count, plates in [
	("AncientPillar", 12, 3), ("AncientPillarBroken", 8, 0), ("AncientPillarStump", 4, 0), ("AncientPillarFallen", 8, 0),
	("AncientLintel", 8, 1), ("AncientGate", 20, 4), ("AncientStairs", 4, 0), ("AncientWall", 12, 0),
	("AncientWallBroken", 8, 0), ("AncientAltar", 12, 3), ("AncientStele", 8, 1), ("AncientRubble", 4, 0),
	("AncientRubbleLarge", 8, 0),
]:
	ruin = {
		"Name": name,
		"Meshes": ["/Game/Props/AncientRuin/" + name],
		"ItemFrom": "Rock",
		"ScaleMin": 1,
		"ScaleMax": 1,
		"ProjectToTerrainPower": 0,
		"IsBig": True,
		"Drops": "BuildingMaterial",
		"Count": count,
		"HitsToBreak": ruin_hits,
		"HighDetailShadow": True,
		"DamageEffect": "/Game/EffectActors/RockDamageEffect.RockDamageEffect_C",
		"BreakEffect": "/Game/EffectActors/RockBreakEffect.RockBreakEffect_C",
	}
	if plates:
		ruin["Salvage"] = {"Name": "CopperPlate", "Count": plates}
	if name in ruin_designs:
		ruin["Design"] = ruin_designs[name]
	props.append(ruin)

ancient_overgrowth = [
	("AncientCrackFern", "Fern"), ("AncientCrackWeed", "Bush"), ("AncientCrackSapling", "Bush"),
	("AncientVineHanging", "Bush"), ("AncientVineDrape", "Bush"), ("AncientVineCreeper", "Bush"), ("AncientVinePillar", "Bush"),
]
for name, item in ancient_overgrowth:
	props.append({
		"Name": name,
		"Meshes": ["/Game/Props/AncientOvergrowth/" + name],
		"ItemFrom": item,
		"ScaleMin": 1,
		"ScaleMax": 1,
		"ProjectToTerrainPower": 0,
		"IsBig": False,
		"Drops": "Organics",
		"Count": 1,
	})

for prop in props:
	if "Meshes" in prop:
		prop["Variations"] = len(prop["Meshes"])

def named_prop(name):
	return [x for x in props if x["Name"] == name][0]

big_bush_variants = {
	"BigBushLush": {"ScaleMin": 2.2, "ScaleMax": 3.6},
	"BigBushDark": {"ScaleMin": 1.8, "ScaleMax": 3.2},
	"BigBushDry": {"ScaleMin": 1.0, "ScaleMax": 2.0},
	"BigBushRust": {"ScaleMin": 1.2, "ScaleMax": 2.2},
}
for name, scale in big_bush_variants.items():
	props.append({
		**named_prop("BigBush"),
		**scale,
		"Name": name,
		"ItemFrom": "BigBush",
		"Meshes": ["/Game/Props/BigBush/BigBush"],
		"Variations": 1,
		"Materials": [
			"/Game/Props/BigBush/Bark_Branch_Mat",
			"/Game/Props/BigBush/MI_" + name + "_Branch",
			"/Game/Props/BigBush/MI_" + name + "_Leaf",
			"/Game/Props/BigBush/MI_" + name + "_Billboard",
		],
	})
BIG_BUSHES = ["BigBush", *big_bush_variants]
BUSH_GROVE_CLUSTER = {
	"MinRadius": 2,
	"MaxRadius": 6,
	"MinCount": 5,
	"MaxCount": 12,
	"CenterSpacing": 24,
	"Jitter": 1.5,
	"DensityThreshold": 0.55,
}

SEA_REEF_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 5,
	"MinCount": 5,
	"MaxCount": 12,
	"CenterSpacing": 22,
	"Jitter": 1.5,
	"DensityThreshold": 0.5,
	"CellFrequency": 0.01,
}
SEA_ALGAE_CLUSTER = {
	"MinRadius": 1,
	"MaxRadius": 7,
	"MinCount": 3,
	"MaxCount": 8,
	"CenterSpacing": 20,
	"Jitter": 2,
	"DensityThreshold": 0.5,
}
SEA_LONE_ROCK_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 4,
	"MinCount": 1,
	"MaxCount": 3,
	"CenterSpacing": 48,
	"Jitter": 2,
	"DensityThreshold": 0.6,
}
SEA_MEADOW_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 6,
	"MinCount": 8,
	"MaxCount": 18,
	"CenterSpacing": 18,
	"Jitter": 2,
	"DensityThreshold": 0.5,
}
SEA_OUTCROP_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 6,
	"MinCount": 2,
	"MaxCount": 5,
	"CenterSpacing": 36,
	"Jitter": 2,
	"DensityThreshold": 0.55,
}
SEA_SPONGE_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 3,
	"MinCount": 2,
	"MaxCount": 5,
	"CenterSpacing": 40,
	"Jitter": 1.5,
	"DensityThreshold": 0.65,
}
SEA_PEBBLE_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 6,
	"MinCount": 3,
	"MaxCount": 9,
	"CenterSpacing": 14,
	"Jitter": 1.5,
	"DensityThreshold": 0.45,
}
SEA_BOULDER_FIELD_CLUSTER = {
	"MinRadius": 1,
	"MaxRadius": 8,
	"MinCount": 3,
	"MaxCount": 8,
	"CenterSpacing": 20,
	"Jitter": 2,
	"DensityThreshold": 0.35,
	"CellFrequency": 0.012,
}
SEA_KELP_BED_CLUSTER = {
	"MinRadius": 0,
	"MaxRadius": 5,
	"MinCount": 3,
	"MaxCount": 7,
	"CenterSpacing": 24,
	"Jitter": 2,
	"DensityThreshold": 0.55,
}

proplists = [
	{ 
		"Name": "PrairieDryPropList",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["DryGrass"],
				"Chance": 0.5
			},{
				"Props": ["Broadleaf", "Broadleaf", "Conifer", "BigBushDry"],
				"Chance": 0.0001
			}
		]
	},{ 
		"Name": "PrairiePropList",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["DryGrass"],
				"Chance": 0.35
			},{
				"Props": ["YellowGrass"],
				"Chance": 0.35
			},{
				"Props": ["Broadleaf", "Broadleaf", "Conifer", "BigBushDry"],
				"Chance": 0.0004
			},{
				"Props": ["BigBushDry"],
				"Chance": 0.0015,
				"Mode": "Scatter"
			}
		]
	},
	{ 
		"Name": "DipteroPropList",
		"Array": [
			{
				"Props": ["Broadleaf", "Broadleaf", "Conifer", "Shrub", "BigBushLush"],
				"Chance": 0.01
			},{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["Fern"],
				"Chance": 0.05
			},{
				"Props": ["LongGrass"],
				"Chance": 0.9
			}
		]
	},{ 
		"Name": "VolcanicProps",
		"Array": [
			{
				"Props": ["SmallVolcanicRock"],
				"Chance": 0.02
			},
			{
				"Props": ["VolcanicRock"],
				"Chance": 0.01
			}
		]
	},{
		"Name": "SnowProps",
		"Array": [
			{
				"Props": ["SnowyRock"],
				"Chance": 0.01
			}
		]
	},{
		"Name": "SnowFieldProps",
		"Array": [
			{
				"Props": ["SnowyRock"],
				"Chance": 0.01,
				"Cluster": {"MinRadius": 1, "MaxRadius": 4, "MinCount": 4, "MaxCount": 10, "CenterSpacing": 34,
				            "Jitter": 1.5, "DensityThreshold": 0.8, "CellFrequency": 0.005}
			},{
				"Props": ["SnowyGrass"],
				"Chance": 0.05
			}
		]
	},{
		"Name": "BushlandProps",
		"Array": [
			{
				"Props": ["Shrub", "BigBush", "BigBushLush", "BigBushRust"],
				"Chance": 0.05
			},{
				"Props": ["LongGrass"],
				"Chance": 0.75
			},{
				"Props": ["TallGrass"],
				"Chance": 0.05
			}
		]
	},{ 	
		"Name": "GrasslandProps",
		"Array": [
			{
				"Props": ["Rock"],
				"Chance": 0.005
			},{
				"Props": ["Dandaleon"],
				"Chance": 0.05
			},{
				"Props": ["LongGrass"],
				"Chance": 0.9
			},{
				"Props": ["TallGrass"],
				"Chance": 0.15
			}
		]
	},{ 
		"Name": "RedFlowersProps",
		"Array": [
			{
				"Props": ["RedFlower"],
				"Chance": 0.5
			},{
				"Props": ["LongGrass"],
				"Chance": 0.9
			}
		]
	},{ 
		"Name": "YellowFlowersProps",
		"Array": [
			{
				"Props": ["YellowFlower"],
				"Chance": 0.5
			},{
				"Props": ["LongGrass"],
				"Chance": 0.9
			}
		]
	},{ 
		"Name": "WhiteFlowersProps",
		"Array": [
			{
				"Props": ["WhiteFlower"],
				"Chance": 0.5
			},{
				"Props": ["LongGrass"],
				"Chance": 0.9
			},{
				"Attaches": ["Butterfly"],
				"Chance": 0.001
			}
		]
	},{ 
		"Name": "ForestProps",
		"Array": [
			{
				"Props": ["Broadleaf", "Broadleaf", "Conifer", "Shrub", "BigBush"],
				"Chance": 0.007
			},{
				"Props": ["BigBushRust", "BigBushLush"],
				"Chance": 0.002,
				"Mode": "Scatter"
			},{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["Fern"],
				"Chance": 0.05
			},{
				"Props": ["Dandaleon"],
				"Chance": 0.35
			},{
				"Props": ["LongGrass"],
				"Chance": 0.63
			},{
				"Props": ["Shroom"],
				"Chance": 0.007
			}

		]
	},	{ 
		"Name": "FertileForestProps",
		"Array": [
			{
				"Props": ["Broadleaf"],
				"Chance": 0.004116
			},{
				"Props": ["Conifer", "Shrub", "BigBushLush"],
				"Chance": 0.0056
			},{
				"Props": ["SmallRock"],
				"Chance": 0.005
			},{
				"Props": ["Fern"],
				"Chance": 0.02
			},{
				"Props": ["Dandaleon"],
				"Chance": 0.315
			},{
				"Props": ["YellowFlower"],
				"Chance": 0.07
			},{
				"Props": ["WhiteFlower"],
				"Chance": 0.07
			},{
				"Props": ["LongGrass"],
				"Chance": 0.56
			},{
				"Props": ["TallGrass"],
				"Chance": 0.07
			},{
				"Props": ["Shroom"],
				"Chance": 0.014
			}
		]
	},{ 
		"Name": "PineForestProps",
		"Array": [
			{
				"Props": ["Pine", "Pine", "Pine", "Conifer"],
				"Chance": 0.0096
			},{
				"Props": ["BigBushDark"],
				"Chance": 0.012
			},{
				"Props": ["Rock"],
				"Chance": 0.003
			},{
				"Props": ["SmallRock"],
				"Chance": 0.02
			},{
				"Props": ["Fern"],
				"Chance": 0.08
			},{
				"Props": ["DryGrass"],
				"Chance": 0.245
			},{
				"Props": ["LongGrass"],
				"Chance": 0.14
			},{
				"Props": ["Dandaleon"],
				"Chance": 0.06
			},{
				"Props": ["Shroom"],
				"Chance": 0.04
			}
		]
	},{
		"Name": "UnimplementedProps",
		"Array": [
			{
				"Props": ["Rock"],
				"Chance": 0.01
			}
		]
	},{	
		"Name": "DesertProps",
		"Array": [
			{
				"Props": ["CanyonRock"],
				"Chance": 0.01
			},{
				"Props": ["Cactus"],
				"Chance": 0.01
			},{
				"Props": ["Palm"],
				"Chance": 0.002
			}
		]
	},{	
		"Name": "SeaPlantProps",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["SeaCoral"],
				"Chance": 0.008,
				"Mode": "Cluster",
				"Cluster": SEA_REEF_CLUSTER
			},{
				"Props": ["SeaPlant"],
				"Chance": 0.007,
				"Mode": "Cluster",
				"Cluster": SEA_ALGAE_CLUSTER
			},{
				"Props": ["SeaPlant"],
				"Chance": 0.008,
				"Mode": "Scatter"
			},{
				"Props": ["SeaRock"],
				"Chance": 0.0004,
				"Mode": "Cluster",
				"Cluster": SEA_LONE_ROCK_CLUSTER
			}
		]
	},{	
		"Name": "SeaGrassProps",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["SeaGrass"],
				"Chance": 0.02,
				"Mode": "Cluster",
				"Cluster": SEA_MEADOW_CLUSTER
			},{
				"Props": ["SeaGrass"],
				"Chance": 0.01,
				"Mode": "Scatter"
			},{
				"Props": ["SeaPlant"],
				"Chance": 0.006,
				"Mode": "Scatter"
			}
		]
	},{	
		"Name": "EmptySeaProps",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.05
			},{
				"Props": ["SeaRock"],
				"Chance": 0.0012,
				"Mode": "Cluster",
				"Cluster": SEA_OUTCROP_CLUSTER
			},{
				"Props": ["SeaCoral"],
				"Chance": 0.001,
				"Mode": "Cluster",
				"Cluster": SEA_SPONGE_CLUSTER
			},{
				"Props": ["SeaPlant"],
				"Chance": 0.006,
				"Mode": "Scatter"
			}
		]
	},{	
		"Name": "GravelSeaProps",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.03,
				"Mode": "Cluster",
				"Cluster": SEA_PEBBLE_CLUSTER
			},{
				"Props": ["SeaRock"],
				"Chance": 0.008,
				"Mode": "Cluster",
				"Cluster": SEA_BOULDER_FIELD_CLUSTER
			},{
				"Props": ["SeaPlant"],
				"Chance": 0.006,
				"Mode": "Cluster",
				"Cluster": SEA_KELP_BED_CLUSTER
			}
		]
	},{	
		"Name": "SwampProps",
		"Array": [
			{
				"Props": ["SmallRock"],
				"Chance": 0.01
			},{
				"Props": ["Bush"],
				"Chance": 0.05
			},{
				"Props": ["Moss"],
				"Chance": 0.08
			},{
				"Props": ["LongGrass"],
				"Chance": 0.75
			},{
				"Props": ["Fern"],
				"Chance": 0.05
			},{
				"Props": ["Rogoz"],
				"Chance": 0.5
			},{
				"Props": ["Lily"],
				"Chance": 0.5
			},{
				"Props": ["LilyFlower"],
				"Chance": 0.05
			}
		]
	},{	
		"Name": "SwampForestProps",
		"Array": [
			{
				"Props": ["LongGrass"],
				"Chance": 0.7
			},{
				"Props": ["Fern"],
				"Chance": 0.05
			},{
				"Props": ["Rogoz"],
				"Chance": 0.5
			},{
				"Props": ["BroadleafSmall"],
				"Chance": 0.009
			},{
				"Props": ["Conifer", "BigBushDark"],
				"Chance": 0.0045
			},{
				"Props": ["Shroom"],
				"Chance": 0.01
			}
		]
	},{
		"Name": "ClayBeachProps",
		"Array": [
			{
				"Props": ["YellowGrass"],
				"Chance": 0.28
			},{
				"Props": ["Rogoz"],
				"Chance": 0.5
			},{
				"Props": ["BroadleafSmall"],
				"Chance": 0.0075
			},{
				"Props": ["Conifer", "BigBush"],
				"Chance": 0.0045
			},{
				"Props": ["Shroom"],
				"Chance": 0.02
			}
		]
	},{
		"Name": "ClayProps",
		"Array": [
			{
				"Props": ["YellowGrass"],
				"Chance": 0.12
			},{
				"Props": ["LongGrass"],
				"Chance": 0.2
			},{
				"Props": ["Rogoz"],
				"Chance": 0.06
			},{
				"Props": ["SmallRock"],
				"Chance": 0.02
			}
		]
	},{
		"Name": "MountainProps",
		"Array": [
			{
				"Props": ["Rock"],
				"Chance": 0.04
			},{
				"Props": ["SmallRock"],
				"Chance": 0.08
			},{
				"Props": ["DryGrass"],
				"Chance": 0.1
			},{
				"Props": ["Shrub"],
				"Chance": 0.015
			}
		]
	},{
		"Name": "MountainDarkProps",
		"Array": [
			{
				"Props": ["CanyonRock"],
				"Chance": 0.07
			},{
				"Props": ["VolcanicRock"],
				"Chance": 0.025
			},{
				"Props": ["SmallVolcanicRock"],
				"Chance": 0.05
			},{
				"Props": ["DryGrass"],
				"Chance": 0.03
			}
		]
	},
	{	
		"Name": "SnowGrassProps",
		"Array": [
			{
				"Props": ["SnowyGrass"],
				"Chance": 0.2
			},
			{
				"Props": ["SnowyRock"],
				"Chance": 0.01
			},{
				"Props": ["FloatingIce"],
				"Chance": 0.3
			}
		]
	},
	{	
		"Name": "SnowForestProps",
		"Array": [
			{
				"Props": ["SnowyGrass"],
				"Chance": 0.2
			},{
				"Props": ["SnowyPine"],
				"Chance": 0.006
			},{
				"Props": ["SnowyRock"],
				"Chance": 0.01,
				"Cluster": {"MinRadius": 1, "MaxRadius": 4, "MinCount": 3, "MaxCount": 6, "CenterSpacing": 40,
				            "Jitter": 1.5, "DensityThreshold": 0.8, "CellFrequency": 0.005}
			},{
				"Props": ["FloatingIce"],
				"Chance": 0.3
			}
		]
	},
	{
		"Name": "SnowGroveProps",
		"Array": [
			{
				"Props": ["SnowyGrass"],
				"Chance": 0.12
			},{
				"Props": ["SnowyPine"],
				"Chance": 0.006,
				"Mode": "Cluster",
				"Cluster": {"MinRadius": 2, "MaxRadius": 11, "MinCount": 4, "MaxCount": 10, "CenterSpacing": 26,
				            "Jitter": 2.5, "DensityThreshold": 0.5, "CellFrequency": 0.012}
			},{
				"Props": ["SnowyPine"],
				"Chance": 0.0012
			},{
				"Props": ["SnowyRock"],
				"Chance": 0.01,
				"Cluster": {"MinRadius": 1, "MaxRadius": 4, "MinCount": 3, "MaxCount": 6, "CenterSpacing": 40,
				            "Jitter": 1.5, "DensityThreshold": 0.8, "CellFrequency": 0.005}
			},{
				"Props": ["FloatingIce"],
				"Chance": 0.3
			}
		]
	},
	{
		"Name": "TundraProps",
		"Array": [
			{
				"Props": ["SnowyRock"],
				"Chance": 0.006
			},{
				"Props": ["SmallRock"],
				"Chance": 0.02
			},{
				"Props": ["Shrub"],
				"Chance": 0.01
			},{
				"Props": ["SnowyGrass"],
				"Chance": 0.3
			},{
				"Props": ["DryGrass"],
				"Chance": 0.3
			}
		]
	},
	{
		"Name": "ForestTundraProps",
		"Array": [
			{
				"Props": ["SnowyPine", "Pine", "Pine"],
				"Chance": 0.004
			},{
				"Props": ["Shrub", "BigBushDark"],
				"Chance": 0.012
			},{
				"Props": ["SmallRock"],
				"Chance": 0.015
			},{
				"Props": ["Fern"],
				"Chance": 0.03
			},{
				"Props": ["SnowyGrass"],
				"Chance": 0.15
			},{
				"Props": ["DryGrass"],
				"Chance": 0.3
			}
		]
	},
	{
		"Name": "ForestSteppeProps",
		"Array": [
			{
				"Props": ["Broadleaf", "Broadleaf", "Conifer", "BigBush"],
				"Chance": 0.0025
			},{
				"Props": ["BigBushDry", "BigBushDry", "BigBush", "BigBushRust", "Shrub"],
				"Chance": 0.02,
				"Cluster": BUSH_GROVE_CLUSTER
			},{
				"Props": ["SmallRock"],
				"Chance": 0.008
			},{
				"Props": ["DryGrass"],
				"Chance": 0.3
			},{
				"Props": ["LongGrass"],
				"Chance": 0.4
			},{
				"Props": ["YellowGrass"],
				"Chance": 0.1
			}
		]
	},
	{
		"Name": "SemiDesertProps",
		"Array": [
			{
				"Props": ["CanyonRock"],
				"Chance": 0.006
			},{
				"Props": ["Cactus"],
				"Chance": 0.004
			},{
				"Props": ["Shrub", "BigBushDry"],
				"Chance": 0.008,
				"Mode": "Scatter"
			},{
				"Props": ["DryGrass"],
				"Chance": 0.22
			}
		]
	},
	{
		"Name": "SavannaProps",
		"Array": [
			{
				"Props": ["Broadleaf", "Palm"],
				"Chance": 0.0015
			},{
				"Props": ["BigBushDry", "BigBushDry", "Shrub"],
				"Chance": 0.006,
				"Mode": "Scatter"
			},{
				"Props": ["SmallRock"],
				"Chance": 0.006
			},{
				"Props": ["DryGrass"],
				"Chance": 0.4
			},{
				"Props": ["YellowGrass"],
				"Chance": 0.25
			}
		]
	},
	{
		"Name": "WoodlandProps",
		"Array": [
			{
				"Props": ["Broadleaf", "Palm", "Conifer"],
				"Chance": 0.003
			},{
				"Props": ["Shrub", "BigBushLush", "BigBushDry"],
				"Chance": 0.02
			},{
				"Props": ["SmallRock"],
				"Chance": 0.006
			},{
				"Props": ["LongGrass"],
				"Chance": 0.45
			},{
				"Props": ["DryGrass"],
				"Chance": 0.2
			},{
				"Props": ["YellowFlower"],
				"Chance": 0.03
			}
		]
	}
]

ore_props = []
for ore in ore_types:
	ore_props.append(ore["Name"]+"Cluster")
ore_props.append("OilCluster")

starter_ore_props = ["ChalcopyriteCluster", "CoalCluster", "PyriteCluster"]
rare_ore_props = ["ThorianiteCluster", "PyroplatiteCluster"]

ore_prop_records = []
for name in starter_ore_props + ["MagnetiteCluster", "MalachiteCluster", "OilCluster", "CinnabarCluster", "BauxiteCluster", "RubyCluster"] + rare_ore_props:
	record = {"Props": [name], "Weight": 1}
	if name in starter_ore_props:
		record["Starter"] = True
	if name in rare_ore_props:
		record["Rare"] = True
	ore_prop_records.append(record)

objects_array = []

streamed_prop_names = {
	"Dandaleon", "Fern", "LongGrass", "YellowGrass", "DryGrass",
	"TallGrass", "SeaGrass", "SeaPlant", "SnowyGrass",
	"YellowFlower", "RedFlower", "WhiteFlower",
	"Shroom", "Moss", "Rogoz",
	"SmallRock", "SmallVolcanicRock",
}
for prop in props:
	if prop["Name"] in streamed_prop_names:
		prop["Streamed"] = True
		prop["NoCollision"] = True

range_mul_by_name = {
	"Shrub": 2.5, **{name: 2.5 for name in BIG_BUSHES},
	"SmallRock": 2.5, "SmallVolcanicRock": 2.5, "SnowyRock": 2.5, "CanyonRock": 2.5,
	"Rogoz": 2.5, "SeaRock": 2.5,
}
for prop in props:
	mul = range_mul_by_name.get(prop["Name"])
	if not mul:
		continue
	prop["RangeMul"] = round(prop["RangeMul"] * mul, 2)

strength_by_name = {
	"Shrub": 1, **{name: 1 for name in BIG_BUSHES}, "Bush": 1, "Cactus": 1, "SeaCoral": 1,
	**{name: 1 for name, _ in ancient_overgrowth}, "Lily": 1, "LilyFlower": 1,
	"BroadleafSmall": 20, "Palm": 20, "FloatingIce": 20,
	"Pine": 60, "SnowyPine": 60, "Conifer": 60, **{ore + "Rubble": 60 for ore in deposit_kits},
	"Broadleaf": 110,
	"CanyonRock": 150, "AncientRubble": 150, **{ore + "Shard": 150 for ore in deposit_kits},
	"Rock": 220, "SnowyRock": 220, "SeaRock": 220, "AncientRubbleLarge": 220,
	"VolcanicRock": 300,
}
for prop in props:
	if prop["Name"] in strength_by_name:
		prop["Strength"] = strength_by_name[prop["Name"]]

for prop in props:
	image = "T_" + prop["Name"] if "Image" not in prop else prop["Image"]

	if "ItemFrom" not in prop:
		item_names = [prop["Name"]] if "Names" in prop else [variation_name(prop, v) for v in range(prop["Variations"])]
		for item_name in item_names:
			objects_array.append({ "Class": "StaticItem",
				"Name": item_name,
				"StackSize": 32,
				"Image": image,
				"Category": "Terrain",
				"Label": [prop["Name"], "props"],
				"DescriptionParts":[["WorldObject","common"]],
			})

	for variation in range(0, prop["Variations"]):
		minable = (
			{"Minable": False, "Result": prop["Drops"], "Count": prop["Count"]}
			if prop.get("Minable") is False
			else {"Result": prop["Drops"], "Count": prop["Count"]}
		)
		temp_prop = { "Class": "StaticProp",
			"Name": variation_name(prop, variation),
			"Mesh": prop["Meshes"][variation] if "Meshes" in prop
				else "/Game/Props/" + prop["Name"] + "/" + prop["Name"] + variation_helper[variation],
			"ScaleMin": prop["ScaleMin"],
			"ScaleMax": prop["ScaleMax"],
			"ProjectToTerrainPower": prop["ProjectToTerrainPower"],
			"AdditiveElevation": prop.get("AdditiveElevation", 0),
			"Item": prop.get("ItemFrom", prop["Name"]),
			"Minable": minable,
			"IsBig": prop["IsBig"],
			"WorldPositionOffsetDisableDistance": prop.get(
				"WorldPositionOffsetDisableDistance", BIG_PROP_WPO_DISTANCE if prop["IsBig"] else SMALL_PROP_WPO_DISTANCE),
		}
		if "DamageEffect" in prop:
			temp_prop["DamageEffect"] = prop["DamageEffect"]
		if "BreakEffect" in prop:
			temp_prop["BreakEffect"] = prop["BreakEffect"]
		if "HitsToBreak" in prop:
			temp_prop["HitsToBreak"] = prop["HitsToBreak"]
		if "HitYield" in prop:
			temp_prop["HitYield"] = prop["HitYield"]
		if "Salvage" in prop:
			temp_prop["Salvage"] = prop["Salvage"]
		if "Design" in prop:
			temp_prop["Design"] = prop["Design"]
		if "RangeMul" in prop:
			temp_prop["RangeMul"] = prop["RangeMul"]
		if "Floating" in prop:
			temp_prop["Floating"] = prop["Floating"]
		if "SurfaceHeightMax" in prop:
			temp_prop["SurfaceHeightMax"] = prop["SurfaceHeightMax"]
		if "SurfaceHeightMin" in prop:
			temp_prop["SurfaceHeightMin"] = prop["SurfaceHeightMin"]
		if "TopHeightMax" in prop:
			temp_prop["TopHeightMax"] = prop["TopHeightMax"]
		if "HighDetailShadow" in prop:
			temp_prop["HighDetailShadow"] = prop["HighDetailShadow"]
		if "Streamed" in prop:
			temp_prop["Streamed"] = prop["Streamed"]
		if "NoCollision" in prop:
			temp_prop["NoCollision"] = prop["NoCollision"]
		if "GuardsGround" in prop:
			temp_prop["GuardsGround"] = prop["GuardsGround"]
		if "Strength" in prop:
			temp_prop["Strength"] = prop["Strength"]
		if "Materials" in prop:
			temp_prop["Materials"] = prop["Materials"]
		if "Satellites" in prop:
			temp_prop["Satellites"] = prop["Satellites"]
			temp_prop["SatelliteCount"] = prop["SatelliteCount"]
		if "Rubble" in prop:
			temp_prop["Rubble"] = prop["Rubble"]
			temp_prop["RubbleCount"] = prop["RubbleCount"]
		objects_array.append(temp_prop)

DENSITY_MUL = 0.6

TREE_PROPS = {"Broadleaf", "Conifer", "Pine", "SnowyPine", "Palm"}

CLUSTER_PROPS = {
	"Shrub", *BIG_BUSHES, "Bush", "Moss", "Fern", "Cactus",
	"Rock", "SmallRock", "VolcanicRock", "SmallVolcanicRock", "SnowyRock", "CanyonRock",
}

DEFAULT_CLUSTER = {
	"MinRadius": 2,
	"MaxRadius": 7,
	"MinCount": 3,
	"MaxCount": 10,
	"CenterSpacing": 14,
	"Jitter": 1.5,
	"DensityThreshold": 0.5,
}

SPARSE_CLUSTER = {
	**DEFAULT_CLUSTER,
	"MinCount": 2,
	"MaxCount": 5,
	"CenterSpacing": 20,
	"DensityThreshold": 0.45,
}

DESERT_CLUSTER = {
	**DEFAULT_CLUSTER,
	"MinCount": 2,
	"MaxCount": 4,
	"CenterSpacing": 18,
	"DensityThreshold": 0.48,
}

PROP_CLUSTER_SETTINGS = {
	"Cactus": DESERT_CLUSTER,
	"Rock": SPARSE_CLUSTER,
	"SmallRock": SPARSE_CLUSTER,
	"VolcanicRock": SPARSE_CLUSTER,
	"SmallVolcanicRock": SPARSE_CLUSTER,
	"SnowyRock": SPARSE_CLUSTER,
	"CanyonRock": SPARSE_CLUSTER,
}

PROPS_GENERATOR_SOURCES = [
	("PrairieDryProps", "PrairieDryPropList"),
	("PrairieProps", "PrairiePropList"),
	("DipteroProps", "DipteroPropList"),
	("BogProps", "SwampProps"),
	("BogForestProps", "SwampForestProps"),
	("OreProps", "ClayBeachProps"),
	("ClayProps", "ClayProps"),
	("MountainProps", "MountainProps"),
	("MountainDarkProps", "MountainDarkProps"),
	("GrasslandProps", "GrasslandProps"),
	("GrasslandPropsRed", "RedFlowersProps"),
	("GrasslandPropsWhite", "WhiteFlowersProps"),
	("GrasslandPropsYellow", "YellowFlowersProps"),
	("BushlandProps", "BushlandProps"),
	("ForestProps", "ForestProps"),
	("PineForestProps", "PineForestProps"),
	("FertileForestProps", "FertileForestProps"),
	("SeaPlantProps", "SeaPlantProps"),
	("SeaGrassProps", "SeaGrassProps"),
	("EmptySeaProps", "EmptySeaProps"),
	("GravelSeaProps", "GravelSeaProps"),
	("VolcanicProps", "VolcanicProps"),
	("SandlandProps", "DesertProps"),
	("SnowProps", "SnowFieldProps"),
	("SnowGrassGenerator", "SnowGrassProps"),
	("SnowForestGenerator", "SnowForestProps"),
	("SnowGroveGenerator", "SnowGroveProps"),
	("HillsProps", "GrasslandProps"),
	("HillsForestProps", "BushlandProps"),
	("MountainSnowProps", "SnowProps"),
	("TundraProps", "TundraProps"),
	("ForestTundraProps", "ForestTundraProps"),
	("ForestSteppeProps", "ForestSteppeProps"),
	("SemiDesertProps", "SemiDesertProps"),
	("SavannaProps", "SavannaProps"),
	("WoodlandProps", "WoodlandProps"),
]

def expand_prop_variations(prop_names):
	result = []
	for prop_name in prop_names:
		prop = named_prop(prop_name)
		for variation in range(prop["Variations"]):
			result.append(variation_name(prop, variation))
	return result

def emit_static_proplist(list_name, prop_names):
	objects_array.append({
		"Class": "StaticPropList",
		"Name": list_name,
		"Array": [{
			"Props": expand_prop_variations(prop_names),
			"Weight": 1,
		}],
	})

def cluster_settings_for(prop_names):
	for prop_name in prop_names:
		if prop_name in PROP_CLUSTER_SETTINGS:
			return PROP_CLUSTER_SETTINGS[prop_name]
	return DEFAULT_CLUSTER

def is_cluster_layer(prop_names):
	if any(p in TREE_PROPS for p in prop_names):
		return False
	return any(p in CLUSTER_PROPS for p in prop_names)

def layer_seed_offset(list_name):
	return zlib.crc32(list_name.encode("utf-8")) & 0x03FFFFFF

def layers_from_legacy_proplist(generator_name, legacy_plist):
	layers = []
	for index, entry in enumerate(legacy_plist["Array"]):
		if "Attaches" in entry:
			continue
		prop_names = entry.get("Props", [])
		if not prop_names:
			continue
		chance = entry["Chance"]
		list_name = f"{generator_name}_L{index}_{prop_names[0]}"
		emit_static_proplist(list_name, prop_names)
		mode = entry.get("Mode", "Cluster" if is_cluster_layer(prop_names) else "Scatter")
		if mode == "Cluster":
			layers.append({
				"Mode": "Cluster",
				"PropList": list_name,
				"Cluster": entry.get("Cluster", cluster_settings_for(prop_names)),
				"SeedOffset": layer_seed_offset(list_name),
			})
		else:
			layers.append({
				"Mode": "Scatter",
				"PropList": list_name,
				"Density": round(chance * DENSITY_MUL, 6),
				"SeedOffset": layer_seed_offset(list_name),
			})
	return layers

proplist_by_name = {entry["Name"]: entry for entry in proplists}

for generator_name, legacy_name in PROPS_GENERATOR_SOURCES:
	legacy_plist = proplist_by_name[legacy_name]
	layers = layers_from_legacy_proplist(generator_name, legacy_plist)
	objects_array.append({
		"Class": "PropsGenerator",
		"Name": generator_name,
		"Layers": layers,
	})

objects_array.append({
    "Class": "StaticPropList",
	"Name": "OreProps",
	"Array": ore_prop_records,
})
	
data = {
	"Objects": objects_array
}

write_file("Generated/Mixed/props.json", data)