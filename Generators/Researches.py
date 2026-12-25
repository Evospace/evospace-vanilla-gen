from Common import *
from Materials import *
import copy
from NuclearResearches import *
from EquipmentResearches import *
from PartsResearchHelper import *

researches = []
replaced_levels = {}
legacy_levels = {}
legacy_level_bases = {"AutomaticHammer": "BasicMachines", "Macerator": "BasicMachines", "Conveyor": "Automatization", "Splitter": "Automatization"}
legacy_lamps = ["CopperLamp", "Lamp", "AluminiumLamp", "StainlessSteelLamp", "TitaniumLamp", "CompositeLamp", "NeutroniumLamp"]
bonus_slots = 11

def level_cost(research_base, i, this_level):
	cost_mul = research_base.get("CostMul", 1)
	if isinstance(cost_mul, list):
		cost_mul = cost_mul[this_level]
	elif "CostMuls" in research_base:
		cost_mul = research_base["CostMuls"][this_level]
	return research_base.get("CostExact", tiers_base_cost[i] * cost_mul)

def level_unlocks(research_base, i):
	return [[j[0], j[1].replace("%Material%", tier_material[i])] for j in research_base.get("Unlocks", [])]

def replace_level(research_base, this_level, old_name, replacement):
	replaced_levels[old_name] = replacement
	legacy_name = legacy_level_bases.get(research_base["Name"], research_base["Name"]) + str(this_level)
	legacy_levels.setdefault(legacy_name, []).append(replacement[-1])

item_labels = {}

def item_label(name):
	if not item_labels:
		for data in get_generated_files().values():
			for obj in data.get("Objects", []) if isinstance(data, dict) else []:
				if isinstance(obj, dict) and obj.get("Class", "").startswith("StaticItem") and "Label" in obj:
					item_labels[obj["Name"]] = obj["Label"]
	if name not in item_labels:
		raise Exception(f"Researches: version card {name} names no item with a label")
	return item_labels[name]

def append_levels(research_base):
	mini, maxi = 0, 1
	if "Levels" in research_base:
		mini, maxi = research_base["Levels"][0], research_base["Levels"][1] + 1

	research = copy.deepcopy(research_base)
	for key in ("RequiredResearchArr", "MainResearchArr", "DecorationsArr", "UnlockFirst", "CostMul", "CostMuls", "CostExact"):
		research.pop(key, None)
	research.setdefault("RequiredResearch", [])
	research["RequiredResearch"].extend(research_base.get("RequiredResearchArr", [[]])[0])
	if research_base.get("MainResearchArr", [False])[0]:
		research["MainResearch"] = True
	if "Unlocks" in research_base:
		research["Unlocks"] = level_unlocks(research_base, mini) + [[j[0], j[1].replace("%Material%", tier_material[mini])] for j in research_base.get("UnlockFirst", [])]
	if "DecorationsArr" in research_base:
		research["Decorations"] = list(research_base["DecorationsArr"][0])
	research.update({
		"Levels": [mini, mini],
		"Tier": mini,
		"Complexity": level_cost(research_base, mini, 0),
	})
	researches.append(research)

	previous_card = research["Name"]
	for i in range(mini + 1, maxi):
		this_level = i - mini
		old_name = research_base["Name"] + str(this_level)
		cost = level_cost(research_base, i, this_level)
		unlocks = level_unlocks(research_base, i)
		decorations = list(research_base["DecorationsArr"][this_level]) if "DecorationsArr" in research_base else []
		inventory = research_base["Class"] == "StaticResearchBonusInventory"

		if i == 1:
			research.setdefault("Unlocks", []).extend(unlocks)
			if decorations:
				research.setdefault("Decorations", []).extend(decorations)
			if inventory:
				research["BonusSlots"] = research.get("BonusSlots", bonus_slots) + bonus_slots
			research["Complexity"] += cost
			replace_level(research_base, this_level, old_name, [research["Name"]])
			continue

		if inventory:
			researches.append({
				"Class": research_base["Class"],
				"Name": old_name,
				"Label": research_base["Label"],
				"Image": research_base["Image"],
				"RequiredResearch": [previous_card],
				"Levels": [i, i],
				"Tier": i,
				"Complexity": cost,
				"BonusSlots": bonus_slots,
			})
			previous_card = old_name
			continue

		if not unlocks and not decorations:
			raise Exception(f"Researches: level {i} of {research_base['Name']} opens nothing")
		card = unlocks[0][1] if unlocks else decorations[0]
		researches.append({
			"Class": "StaticResearchTechnology",
			"Name": card,
			"Label": item_label(card) if unlocks else research_base["Label"],
			"RequiredResearch": [previous_card],
			"Levels": [i, i],
			"Tier": i,
			"Complexity": cost,
		})
		version = {"Technology": card}
		if unlocks:
			version["Unlocks"] = unlocks
		if decorations:
			version["Decorations"] = decorations
		research.setdefault("Versions", []).append(version)
		replace_level(research_base, this_level, old_name, [research["Name"], card])
		previous_card = card

def replace_level_requirements():
	for research in researches:
		required = []
		for name in research.get("RequiredResearch", []):
			for replacement in replaced_levels.get(name, [name]):
				if replacement not in required and replacement != research["Name"]:
					required.append(replacement)
		research["RequiredResearch"] = required


append_levels({
	"Class": research_recipe,
	"Name": "MineralsScan",
	"Label": ["MineralsScan", "researches"],
	"RequiredResearch": [],
	"Unlocks": [["Hand" + r_dict, tier_material[0] + "Furnace"],["Hand" + r_dict, "Dirt"],["Hand" + r_dict, "CopperSpawner"],["Hand" + r_dict, "BuildingMaterial"],["Hand" + r_dict, "Portal"]],
	"MainResearch": True,
})
append_levels({
	"Class": research_decoration,
	"Name": "BasicPlatform",
	"Label": ["BasicPlatform", "misc"],
	"RequiredResearch": ["MineralsScan"],
	"Decorations": ["BasicPlatform"],
})
append_levels({
	"Class": research_decoration,
	"Name": "Bricks",
	"Label": ["Bricks", "misc"],
	"RequiredResearch": ["BasicPlatform"],
	"Decorations": ["Bricks", "FireCup"],
})
decoration_extras = {
	"Terracotta": ["CeramicRoof"],
	"Concrete": ["ConcreteRamp", "ConcreteRamp2", "ConcreteRamp3", "ConcreteBeam", "ConcreteBeam2"],
}
for miscBlock in ["GlassBlock", "StoneTiles", "RedTiles", "DarkTiles", "Terracotta", "TerracottaTiles", "RedBricks", "DarkBricks", "TerracottaBricks"]:
	append_levels({
		"Class": research_decoration,
		"Name": miscBlock,
		"Label": [miscBlock, "misc"],
		"RequiredResearch": ["Bricks"],
		"Decorations": [miscBlock] + decoration_extras.get(miscBlock, []),
		"Levels": [1,1]
	})
for miscBlock in ["Concrete", "ConcreteBricks", "ConcreteTiles", "ConcreteSmallTiles"]:
	append_levels({
		"Class": research_decoration,
		"Name": miscBlock,
		"Label": [miscBlock, "misc"],
		"RequiredResearch": ["StoneTiles"],
		"Decorations": [miscBlock] + decoration_extras.get(miscBlock, []),
		"Levels": [2,2]
	})
for miscBlock in ["ReinforcedConcrete", "ReinforcedConcreteTiles", "ReinforcedConcreteSmallTiles", "ReinforcedConcreteBricks", "DangerBlock"]:
	append_levels({
		"Class": research_decoration,
		"Name": miscBlock,
		"Label": [miscBlock, "misc"],
		"RequiredResearch": ["Concrete"],
		"Decorations": [miscBlock],
		"Levels": [3,3]
	})
append_levels({
	"Class": research_decoration,
	"Name": "Roadwork",
	"Label": ["Roadwork", "researches"],
	"RequiredResearch": ["Concrete", "SteelProduction"],
	"Decorations": ["RoadCone", "WarningBarrier", "WarningSign"],
	"Levels": [2,2],
})
append_levels({
	"Class": research_decoration,
	"Name": "DecorativePaint",
	"Label": ["DecorativePaint", "researches"],
	"RequiredResearch": ["Bricks"],
	"Decorations": ["Paint" + color for color in ["White", "Gray", "Black", "Red", "Green", "Blue", "Yellow", "Magenta", "Cyan", "Copper", "Steel", "StainlessSteel", "Titanium", "HardMetal", "Gold"]],
	"Levels": [1,1],
})
metal_block_decorations = [[] for _ in tier_material]
for material in materials:
	if "Block" in material.get("Items", []):
		metal_block_decorations[metal_block_level(material)].append(material["Name"] + "Block")
append_levels({
	"Class": research_decoration,
	"Name": "MetalBlocks",
	"Label": ["MetalBlocks", "researches"],
	"RequiredResearch": ["Bricks"],
	"DecorationsArr": metal_block_decorations[1:8],
	"Levels": [1,7],
	"CostMul": 0.1,
})
append_levels({
	"Class": research_decoration,
	"Name": "WireCover",
	"Label": ["WireCover", "props"],
	"RequiredResearch": ["PowerTransmission"],
	"Decorations": ["WireCover"],
	"Levels": [1,1],
})
append_levels({
	"Class": research_decoration,
	"Name": "Designable",
	"Label": ["Designable", "researches"],
	"RequiredResearch": ["Bricks"],
	"Decorations": ["Stairs", "Corner", "Beam", "Scaffold"],
	"Levels": [1,1],
})
append_levels({
	"Class": research_decoration,
	"Name": "Designable2",
	"Label": ["TwoWorldsFormat", "common", ["Designable", "researches"], [level_labels[1], "common"]],
	"RequiredResearch": ["Designable"],
	"Decorations": ["Column", "Floor", "Fence"],
	"Levels": [2,2],
})
append_levels({
	"Class": research_decoration,
	"Name": "Designable3",
	"Label": ["TwoWorldsFormat", "common", ["Designable", "researches"], [level_labels[2], "common"]],
	"RequiredResearch": ["Designable2"],
	"Decorations": ["Chair", "Table"],
	"Levels": [3,3],
})
append_levels({
	"Class": research_recipe,
	"Name": "Chest",
	"Label": ["Chest", "machines"],
	"RequiredResearch": ["MineralsScan"],
	"Unlocks": [["Hand" + r_dict, "%Material%Chest"] ],
	"Levels":[0,7],
	"CostMul": 3,
})
append_levels({
	"Class": research_recipe,
	"Name": "SingleTypeStorage",
	"Label": ["SingleTypeStorage", "researches"],
	"RequiredResearch": ["Chest" ],
	"MainResearch": True,
	"Levels":[1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%ItemRack"] ],
})
append_levels({
	"Class": research_recipe,
	"Name": "StorageCore",
	"Label": ["StorageCore", "parts"],
	"RequiredResearch": ["SingleTypeStorage"],
	"Levels": [4,4],
	"Unlocks": [["Hand" + r_dict, "StorageCore"]],
	"CostMul": 3,
})
append_levels({
	"Class": research_recipe,
	"Name": "DeepStorage",
	"Label": ["DeepStorage", "machines"],
	"RequiredResearch": ["StorageCore"],
	"Levels": [4,7],
	"Unlocks": [["Hand" + r_dict, "%Material%DeepStorage"]],
	"CostMul": 5,
})
append_levels({
	"Class": "StaticResearchBonusInventory",
	"Name": "InventoryUpgrade",
	"Label": ["InventoryUpgrade", "researches"],
	"Image": "T_InventoryUpgrade",
	"RequiredResearchArr": [["Chest"],["Chest1"],["Chest2"],["Chest3"],["Chest4"],["Chest5"],["Chest6"],[],[],[],[],[],[],[]],
	"Unlocks": [],
	"Levels": [0,7],
	"CostMuls": [10, 10, 10, 10, 10, 100, 100, 100],
})
append_levels({
	"Class": research_recipe,
	"Name": "PowerTransmission",
	"Label": ["PowerTransmission", "researches"],
	"RequiredResearch": ["PowerGeneration"],
	"Unlocks": [["Hand" + r_dict, "CopperConnector"]],
	"Levels": [0, 0],
	"CostExact": 100,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "ResearchLaboratory",
	"Label": ["ResearchLaboratory", "parts"],
	"RequiredResearch": ["Oven"],
	"Unlocks": [["Hand" + r_dict, "%Material%ResearchLaboratory"]],
	"Levels": [1, 1],
	"CostMul": 2.5,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "ElectricFurnace",
	"Label": ["ElectricFurnace", "machines"],
	"Levels": [2,7],
	"RequiredResearch": ["CopperWire", "SteelProduction"],
	"Unlocks": [["Hand" + r_dict, "%Material%ElectricFurnace"] ],
})
append_levels({
	"Class": research_recipe,
	"Name": "ElectricalSwitch",
	"Label": ["ElectricalSwitch", "machines"],
	"RequiredResearch": ["CopperWire","SteelProduction"],
	"Unlocks": [["Hand" + r_dict, tier_material[2] + "ElectricalSwitch"]],
	"Levels": [2,2],
})
append_levels({
	"Class": research_recipe,
	"Name": "PowerPole",
	"Label": ["PowerPole", "machines"],
	"RequiredResearch": ["ElectricalSwitch"],
	"Unlocks": [["Hand" + r_dict, "PowerPole"]],
	"Levels": [2,2],
})
append_levels({
	"Class": research_recipe,
	"Name": "Diode",
	"Label": ["Diode", "machines"],
	"RequiredResearch": ["ElectricalSwitch"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Diode"] ],
})
append_levels({
	"Class": research_recipe,
	"Name": "PowerGeneration",
	"Label": ["PowerGeneration", "researches"],
	"RequiredResearch": ["Metalwork"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%CompactGenerator"],["Hand" + r_dict, "%Material%StirlingEngine"]],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "SteelProduction",
	"Label": ["SteelProduction", "researches"],
	"RequiredResearch": ["Oven"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%BlastFurnace"]],
	"UnlockFirst": get_parts_unlocks(tier_material[2]) + [
		["Hand" + r_dict, "GoldWire"],
		[assembler_r_dict, "GoldWire2"],
	],
	"MainResearch": True,
	"CostMuls": [5, 2.5, 1.5, 1, 1, 1, 1, 1]
})
append_levels({
	"Class": research_recipe,
	"Name": "AdvancedSmelting",
	"Label": ["AdvancedSmelting", "researches"],
	"RequiredResearch": ["SteelProduction"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%ArcSmelter"] ],
	"MainResearch": True,
	"CostMuls": [4, 2, 1.5, 1, 1, 1, 1, 1, 1]
})
append_levels({
	"Class": research_recipe,
	"Name": "SmallSolarPanel",
	"Label": ["SmallSolarPanel", "machines"],
	"RequiredResearchArr": [["Electrolyzer1"], ["SiliconWafer"], [], [], [], [], [], [], [], [], []],
	"Levels": [3,7],
	"Unlocks": [["Hand" + r_dict, "%Material%SmallSolarPanel"], ["Hand" + r_dict, "%Material%SolarCell"]],
	"CostMul": 2
})
append_levels({
	"Class": research_recipe,
	"Name": "SolarPanel",
	"Label": ["SolarPanel", "machines"],
	"RequiredResearch": ["SmallSolarPanel"],
	"Levels": [3,7],
	"Unlocks": [["Hand" + r_dict, "%Material%SolarPanel"] ],
	"CostMul": 8
})
append_levels({
	"Class": research_recipe,
	"Name": "Electrolyzer",
	"Label": ["Electrolyzer", "machines"],
	"RequiredResearch": ["SteelProduction"], 
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Electrolyzer"] ],
	"MainResearch": True,
	"CostMul": 3
})
append_levels({
	"Class": research_recipe,
	"Name": "AluminiumReduction",
	"Label": ["AluminiumReduction", "researches"],
	"RequiredResearch": ["Electrolyzer"], 
	"Levels": [2,2],
	"Unlocks": [["Electrolyzer" + r_dict, "AluminiumOxideDust"], ["Electrolyzer" + r_dict, "AluminiumOreDust"]],
	"MainResearch": True,
	"CostMul": 2.5
})
append_levels({
	"Class": research_recipe,
	"Name": "AluminiumProduction",
	"Label": ["AluminiumProduction", "researches"],
	"RequiredResearch": ["AdvancedSmelting", "AluminiumReduction"],
	"Unlocks": get_parts_unlocks(tier_material[3]) + [["Hand" + r_dict, "AluminiumFoil"],["Assembler" + r_dict, "AluminiumFoil"],["Hand" + r_dict, "Cell"]],
	"Levels": [3,3],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Smelting",
	"Label": ["Smelting", "researches"],
	"RequiredResearch": ["MineralsScan"],
	"Unlocks": [["Hand" + r_dict, "%Material%Smelter"]],
	"Levels": [0,2],
	"MainResearch": True
})
append_equipment([-1,3], append_levels, researches)
append_levels({
	"Class": research_recipe,
	"Name": "Metalwork",
	"Label": ["Metalwork", "researches"],
	"RequiredResearch": ["Smelting"],
	"Unlocks": get_parts_unlocks(tier_material[1], False),
	"Levels": [1,1],
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "FluidTransfer",
	"Label": ["FluidTransfer", "researches"],
	"RequiredResearch": ["Metalwork"],
	"Unlocks": [["Hand" + r_dict, "CopperPipe"], ["Constructor" + r_dict, "CopperPipe"]],
	"Levels": [1,1],
	"CostMul": 0.5,
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "Valve",
	"Label": ["Vent", "machines"],
	"RequiredResearch": ["Metalwork"],
	"Unlocks": [["Hand" + r_dict, tier_material[1] + "Vent"]],
	"Levels": [1,1],
})
append_levels({
	"Class": research_recipe,
	"Name": "AutomaticHammer",
	"Label": ["AutomaticHammer", "machines"],
	"RequiredResearch": ["Metalwork"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%AutomaticHammer"]],
	"CostMul":[0.1, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Macerator",
	"Label": ["Macerator", "machines"],
	"RequiredResearch": ["AutomaticHammer"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Macerator"]],
	"CostMul":[0.1, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Flywheel",
	"Label": ["Flywheel", "machines"],
	"RequiredResearch": ["AutomaticHammer", "SteelProduction"],
	"Unlocks": [["Hand" + r_dict, "%Material%KineticAccumulator"]],
	"UnlockFirst": [["Hand" + r_dict, "%Material%Shaft"]],
	"Levels": [2,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "Destroyer",
	"Label": ["Destroyer", "machines"],
	"Levels": [1,7],
	"RequiredResearch": ["Furnace"],
	"Unlocks": [["Hand" + r_dict, "%Material%Destroyer"]],
})
append_levels({
	"Class": research_recipe,
	"Name": "Pump",
	"Label": ["Pump", "machines"],
	"RequiredResearch": ["Automatization"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Pump"] ],
	"UnlockFirst": [["Hand" + r_dict, "WaterWell"]],
	"CostMul":0.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Container",
	"Label": ["Container", "machines"],
	"RequiredResearchArr": [["Chest"],["Chest1"],["Chest2"],["Chest3"],["Chest4"],["Chest5"],["Chest6"],[],[],[],[],[],[],[]],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Container"] ],
	"MainResearch": True,
	"CostMul": 3,
})
append_levels({
	"Class": research_recipe,
	"Name": "FluidFurnace",
	"Label": ["FluidFurnace", "machines"],
	"RequiredResearch": ["Furnace"],
	"Unlocks": [["Hand" + r_dict, "%Material%FluidFurnace"] ],
	"Levels": [1,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "Automatization",
	"Label": ["Automatization", "researches"],
	"RequiredResearch": ["AutomaticHammer"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%RobotArm"]],
	"CostMul":[0.1, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Conveyor",
	"Label": ["Conveyor", "machines"],
	"RequiredResearch": ["Automatization"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Conveyor"]],
	"CostMul":[0.1, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Splitter",
	"Label": ["Splitter", "machines"],
	"RequiredResearch": ["Conveyor"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Splitter"]],
	"CostMul":[0.1, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25],
	"MainResearch": True,
})
append_levels({
	"Class": "StaticResearchToolUnlock",
	"Name": "ConstructionTool",
	"Label": ["ConstructionTool", "parts"],
	"RequiredResearch": ["Automatization"],
	"Tool": "ConstructionTool",
	"Levels": [1,1],
})
append_levels({
	"Class": "StaticResearchToolUnlock",
	"Name": "DeconstructionTool",
	"Label": ["DeconstructionTool", "parts"],
	"RequiredResearch": ["ConstructionTool"],
	"Tool": "DeconstructionTool",
	"Levels": [1,1],
})
append_levels({
	"Class": "StaticResearchToolUnlock",
	"Name": "UpgradeTool",
	"Label": ["UpgradeTool", "parts"],
	"RequiredResearch": ["ConstructionTool", "Automatization1"],
	"Tool": "UpgradeTool",
	"Levels": [2,2],
})
append_levels({
	"Class": research_recipe,
	"Name": "DroneStation",
	"Label": ["DroneStation", "machines"],
	"RequiredResearch": ["ConstructionTool", "ElectricEngine1"],
	"Levels": [3,4],
	"Unlocks": [["Hand" + r_dict, "%Material%DroneStation"]],
	"UnlockFirst": [["Hand" + r_dict, "Drone"]],
	"CostMul": 3,
})
append_levels({
	"Class": "StaticResearchModifier",
	"Name": "DroneSpeed",
	"Label": ["DroneSpeed", "modifiers"],
	"Image": "T_DroneStation",
	"RequiredResearch": ["DroneStation"],
	"Levels": [3,3],
	"Modifier": "DroneSpeed",
	"BonusValue": 100,
	"CostMul": 3,
})
append_levels({
	"Class": research_recipe,
	"Name": "Loader",
	"Label": ["Loader", "machines"],
	"RequiredResearch": ["Automatization"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Loader"]],
	"CostMul": 2,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Sorter",
	"Label": ["Sorter", "machines"],
	"RequiredResearch": ["Automatization1"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Sorter"]],
	"CostMul": 3,
})
append_levels({
	"Class": research_recipe,
	"Name": "AutomaticMining",
	"Label": ["AutomaticMining", "researches"],
	"RequiredResearch": ["Automatization"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%DrillingRig"] ],
	"CostMuls":[0.1, 0.75, 2.0, 3.0, 4.0, 5.0, 6.0],
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "Pumpjack",
	"Label": ["Pumpjack", "machines"],
	"RequiredResearch": ["AutomaticMining2"],
	"Unlocks": [["Hand" + r_dict, "%Material%Pumpjack"] ],
	"Levels": [4,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "AutomaticFarm",
	"Label": ["AutomaticFarm", "machines"],
	"RequiredResearchArr": [["Automatization"],["Automatization1"],["Automatization2"],["Automatization3"],["Automatization4"],["Automatization5"],["Automatization6"],],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%AutomaticFarm"] ],
	"CostMul":0.5,
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "HeatTransferring",
	"Label": ["HeatTransferring", "researches"],
	"RequiredResearch": ["Smelting"],
	"Unlocks": [["Hand" + r_dict, "%Material%HeatPipe"] ],
	"Levels":[1,1],
	"CostMul":0.5,
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "KineticHeater",
	"Label": ["KineticHeater", "machines"],
	"RequiredResearch": ["HeatTransferring"],
	"Unlocks": [["Hand" + r_dict, "%Material%KineticHeater"] ],
	"Levels":[1,7],
	"CostMul":1,
})
append_levels({
	"Class": research_recipe,
	"Name": "AtmosphericCondenser",
	"Label": ["AtmosphericCondenser", "machines"],
	"RequiredResearch": ["AutomaticFarm"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%AtmosphericCondenser"] ],
	"CostMul":0.5,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Oven",
	"Label": ["Oven", "machines"],
	"RequiredResearch": ["Furnace",],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Oven"] ],
	"MainResearch": True,
	"CostMul":3,
})
append_levels({
	"Class": research_recipe,
	"Name": "DistributedComputing",
	"Label": ["DistributedComputing", "researches"],
	"RequiredResearchArr": [["PowerGeneration"], ["AdvancedCircuit"], ["Processor"], ["QuantumCircuit"], ["QuantumProcessor"], ["QuantumBrain"]],
	"Unlocks": [["Hand" + r_dict, "%Material%Computer"] ],
	"Levels": [1,6],
	"MainResearchArr": [True,True,True,True,True,True,True],
	
})
append_levels({
	"Class": research_recipe,
	"Name": "CopperWire",
	"Label": ["CopperWire", "parts"],
	"RequiredResearch": ["DistributedComputing"],
	"Levels": [1,1],
	"Unlocks": [["Hand" + r_dict, "CopperWire"],[assembler_r_dict, "CopperWire"]],
	"MainResearch": True,
	"CostMul": 0.125
})
append_levels({
	"Class": research_recipe,
	"Name": "CircuitBoard",
	"Label": ["CircuitBoard", "parts"],
	"RequiredResearch": ["CopperWire"],
	"Levels": [1,1],
	"Unlocks": [["Hand" + r_dict, "CircuitBoard"]],
	"CostExact": 60,
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "CircuitBoard2",
	"Label": ["TwoWorldsFormat", "common", ["CircuitBoard", "parts"], ["II", "common"]],
	"RequiredResearch": ["CircuitBoard", "Polyethylene"],
	"Levels": [3,3],
	"Unlocks": [[assembler_r_dict, "CircuitBoard2"]],
	"CostMul":1.5
})
append_levels({
	"Class": research_recipe,
	"Name": "CircuitBoard3",
	"Label": ["TwoWorldsFormat", "common", ["CircuitBoard", "parts"], ["III", "common"]],
	"RequiredResearch": ["CircuitBoard2", "CarbonFiber"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "CircuitBoard3"]],
	"CostMul":0.5
})
append_levels({
	"Class": research_recipe,
	"Name": "Triod",
	"Label": ["Triod", "parts"],
	"RequiredResearch": ["CircuitBoard"],
	"Unlocks": [["Hand" + r_dict, "Triod"],[assembler_r_dict, "Triod"]],
	"Levels": [1,1],
	"CostExact": 70,
	"MainResearch": True
})
append_levels({
	"Class": research_recipe,
	"Name": "Circuit",
	"Label": ["Circuit", "parts"],
	"RequiredResearch": ["Triod"],
	"Unlocks": [["Hand" + r_dict, "Circuit"],[assembler_r_dict, "Circuit"]],
	"Levels": [1,1],
	"MainResearch": True,
	"CostExact": 80,
})
append_levels({
	"Class": research_recipe,
	"Name": "LogicNetworking",
	"Label": ["LogicNetworking", "researches"],
	"RequiredResearch": ["Circuit"],
	"Levels": [1, 1],
	"Unlocks": [
		["Hand" + r_dict, "LogicWire"],
		["Hand" + r_dict, "LogicSensor"],
		["Hand" + r_dict, "LogicInterface"],
	],
	"MainResearch": True,
	"CostMul": 2.0,
})
for name, label, required in [
	("Led", ["Led", "misc"], "LogicNetworking"),
	("SteelButton", ["machines_label_format", "common", ["Steel", "common"], ["Button", "machines"]], "LogicNetworking"),
	("SteelToggleButton", ["machines_label_format", "common", ["Steel", "common"], ["ToggleButton", "machines"]], "SteelButton"),
	("SteelPressurePlate", ["machines_label_format", "common", ["Steel", "common"], ["PressurePlate", "machines"]], "SteelToggleButton"),
	("LogicTransceiver", ["LogicTransceiver", "machines"], "LogicNetworking"),
	("Speaker", ["Speaker", "machines"], "Led"),
]:
	append_levels({
		"Class": research_recipe,
		"Name": name,
		"Label": label,
		"RequiredResearch": [required],
		"Levels": [1, 1],
		"Unlocks": [["Hand" + r_dict, name]],
		"CostMul": 2.0,
	})
append_levels({
	"Class": research_recipe,
	"Name": "Circuit2",
	"Label": ["TwoWorldsFormat", "common", ["Circuit", "parts"], ["II", "common"]],
	"RequiredResearch": ["Circuit", "Transistor"],
	"Unlocks": [[assembler_r_dict, "Circuit2"]],
	"Levels": [1,1],
	"MainResearch": True,
	"CostExact": 8000,
})
append_levels({
	"Class": research_recipe,
	"Name": "Furnace",
	"Label": ["Furnace", "machines"],
	"RequiredResearch": ["PowerGeneration"],
	"Levels": [1,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Furnace"] ],
	"MainResearchArr": [True,True,False,False,False,False,False],
	"CostMul": 2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Boiler",
	"Label": ["Boiler", "machines"],
	"RequiredResearch": ["PowerGeneration", "SteelProduction"],
	"Unlocks": [["Hand" + r_dict, "%Material%Boiler"]],
	"Levels": [2,7],
	"MainResearchArr": [True,True,False,False,False,False,False],
})
append_levels({
	"Class": research_recipe,
	"Name": "SteamEngine",
	"Label": ["SteamEngine", "machines"],
	"RequiredResearch": ["Boiler"],
	"Unlocks": [["Hand" + r_dict, "%Material%SteamEngine"]],
	"Levels": [2,7],
	"MainResearch": True,
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Resistor",
	"Label": ["Resistor", "parts"],
	"RequiredResearch": ["Circuit"],
	"Levels": [2,2],
	"Unlocks": [["Hand" + r_dict, "Resistor"],[assembler_r_dict, "Resistor2"]],
	"MainResearch": True,
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Resistor2",
	"Label": ["TwoWorldsFormat", "common", ["Resistor", "parts"], ["II", "common"]],
	"RequiredResearch": ["Resistor", "Polyethylene"],
	"Levels": [3,3],
	"Unlocks": [[assembler_r_dict, "Resistor3"]],
	"CostMul": 1,
})
append_levels({
	"Class": research_recipe,
	"Name": "Resistor3",
	"Label": ["TwoWorldsFormat", "common", ["Resistor", "parts"], ["III", "common"]],
	"RequiredResearch": ["Resistor2", "Polyethylene", "CrudeTantalum"],
	"Levels": [4,4],
	"Unlocks": [[assembler_r_dict, "Resistor4"]],
	"CostMul": 1,
})
append_levels({
	"Class": research_recipe,
	"Name": "Resistor4",
	"Label": ["TwoWorldsFormat", "common", ["Resistor", "parts"], ["IV", "common"]],
	"RequiredResearch": ["Resistor3", "CarbonFiberSheet"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "Resistor5"]],
	"CostMul": 1,
})
append_levels({
	"Class": research_recipe,
	"Name": "AdvancedCircuit",
	"Label": ["AdvancedCircuit", "parts"],
	"RequiredResearch": ["Resistor"],
	"Levels": [2,2],
	"Unlocks": [["Hand" + r_dict, "AdvancedCircuit"],[assembler_r_dict, "AdvancedCircuit"]],
	"CostMul":1.6,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Transistor",
	"Label": ["Transistor", "parts"],
	"RequiredResearch": ["AdvancedCircuit"],
	"Levels": [2,2],
	"Unlocks": [["Hand" + r_dict, "Transistor"],[assembler_r_dict, "Transistor"]],
	"MainResearch": True,
	"CostMul":3.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Transistor2",
	"Label": ["TwoWorldsFormat", "common", ["Transistor", "parts"], ["II", "common"]],
	"RequiredResearch": ["Transistor", "Polyethylene"],
	"Levels": [2,2],
	"Unlocks": [[assembler_r_dict, "Transistor2"]],
	"CostMul":6.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Transistor3",
	"Label": ["TwoWorldsFormat", "common", ["Transistor", "parts"], ["III", "common"]],
	"RequiredResearch": ["Transistor2"],
	"Levels": [2,2],
	"Unlocks": [[assembler_r_dict, "Transistor3"]],
	"CostMul":12.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Transistor4",
	"Label": ["TwoWorldsFormat", "common", ["Transistor", "parts"], ["IV", "common"]],
	"RequiredResearch": ["Transistor3", "DopedSiliconWafer"],
	"Levels": [2,2],
	"Unlocks": [[assembler_r_dict, "Transistor4"]],
	"CostExact": 4*10**6,
})
append_levels({
	"Class": research_recipe,
	"Name": "SiliconWafer",
	"Label": ["SiliconWafer", "parts"],
	"RequiredResearch": ["IndustrialSmelting"],
	"Unlocks": [["IndustrialSmelter"+r_dict, "SiliconMonocrystal"],[assembler_r_dict, "SiliconWafer"]],
	"Levels": [4,4],
	"MainResearch": True,
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "DopedSiliconWafer",
	"Label": ["DopedSiliconWafer", "parts"],
	"RequiredResearch": ["SiliconWafer", "PlatinumSolution"],
	"Unlocks": [["IndustrialSmelter"+r_dict, "DopedSiliconMonocrystal"],[assembler_r_dict, "DopedSiliconWafer"]],
	"Levels": [6,6]
})
append_levels({
	"Class": research_recipe,
	"Name": "Processor",
	"Label": ["Processor", "parts"],
	"RequiredResearch": ["AdvancedCircuit"],
	"Unlocks": [["Hand" + r_dict, "Processor"]],
	"Levels": [3,3],
	"MainResearch": True,
	"CostMul":2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Capacitor",
	"Label": ["Capacitor", "parts"],
	"RequiredResearch": ["Processor", "Assembler"],
	"Levels": [3,3],
	"Unlocks": [["Hand" + r_dict, "Capacitor"], [assembler_r_dict, "Processor1"]],
	"MainResearch": True,
	"CostMul":1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Capacitor2",
	"Label": ["TwoWorldsFormat", "common", ["Capacitor", "parts"], ["II", "common"]],
	"RequiredResearch": ["Capacitor"],
	"Levels": [3,3],
	"Unlocks": [[assembler_r_dict, "Capacitor2"]],
	"CostMul":3,
})
append_levels({
	"Class": research_recipe,
	"Name": "Capacitor3",
	"Label": ["TwoWorldsFormat", "common", ["Capacitor", "parts"], ["III", "common"]],
	"RequiredResearch": ["Capacitor2", "Polyethylene", "CrudeTantalum"],
	"Levels": [3,3],
	"Unlocks": [[assembler_r_dict, "Capacitor3"]],
	"CostMul":6,
})
append_levels({
	"Class": research_recipe,
	"Name": "Capacitor4",
	"Label": ["TwoWorldsFormat", "common", ["Capacitor", "parts"], ["IV", "common"]],
	"RequiredResearch": ["Capacitor3", "CarbonFiberSheet", "CrudeTantalum"],
	"Levels": [3,3],
	"Unlocks": [[assembler_r_dict, "Capacitor4"]],
	"CostMul":12,
})
append_levels({
	"Class": research_recipe,
	"Name": "Processor2",
	"Label": ["TwoWorldsFormat", "common", ["Processor", "parts"], ["II", "common"]],
	"RequiredResearch": ["Capacitor", "SiliconWafer"],
	"Unlocks": [[assembler_r_dict, "Processor2"]],
	"Levels": [3,3],
	"MainResearch": True,
	"CostMul":4,
})
append_levels({
	"Class": research_recipe,
	"Name": "Processor3",
	"Label": ["TwoWorldsFormat", "common", ["Processor", "parts"], ["III", "common"]],
	"RequiredResearch": ["Processor2", "DopedSiliconWafer"],
	"Unlocks": [[assembler_r_dict, "Processor3"]],
	"Levels": [3,3],
	"CostExact": 4*10**6,
})
append_levels({
	"Class": research_recipe,
	"Name": "Sulfur",
	"Label": ["SulfurSynthesis", "researches"],
	"RequiredResearch": ["IndustrialChemReactor", "PyrolysisUnit"],
	"Levels": [4,4],
	"Unlocks": [["IndustrialChemReactor" + r_dict, "Sulfur"]],
	"MainResearch": True,
	"CostMul": 0.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "SulfuricAcid",
	"Label": ["SulfuricAcidSynthesis", "researches"],
	"RequiredResearch": ["Catalyst"],
	"Levels": [4,4],
	"Unlocks": [["IndustrialChemReactor" + r_dict, "SulfuricAcid"]],
	"MainResearch": True,
	"CostMul": 0.4,
})
append_levels({
	"Class": research_recipe,
	"Name": "Battery",
	"Label": ["Battery", "parts"],
	"RequiredResearch": ["SulfuricAcid"],
	"Levels": [4,4],
	"Unlocks": [[assembler_r_dict, "Battery"],["Hand" + r_dict, "Battery"]],
	"MainResearch": True,
	"CostMul": 0.45,
})
append_levels({
	"Class": research_recipe,
	"Name": "NitricAcid",
	"Label": ["NitricAcid", "parts"],
	"RequiredResearch": ["IndustrialChemReactor"],
	"Levels": [3,3],
	"Unlocks": [[ic_reactor_r_dict, "NitricAcid"], ["ChemicalBath" + r_dict, "MalachiteImpureOreGravel"]],
	"CostMul": 0.2,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "NitroBriquette",
	"Label": ["NitroBriquette", "parts"],
	"RequiredResearch": ["NitricAcid"],
	"Levels": [3,3],
	"Unlocks": [[ic_reactor_r_dict, "NitroBriquette"]],
})
append_levels({
	"Class": research_recipe,
	"Name": "PlatinumSolution",
	"Label": ["PlatinumSolution", "parts"],
	"RequiredResearch": ["NitricAcid"],
	"Levels": [5,5],
	"Unlocks": [
		[ic_reactor_r_dict, "PlatinumSolution"],
		[ic_reactor_r_dict, "AmmoniumChloride"],
		[ic_reactor_r_dict, "Platinum"],
		["Hand" + r_dict, "PlatinumWire"],
		[assembler_r_dict, "PlatinumWire2"],
		["Hand" + r_dict, "PlatinumFoil"],
		[assembler_r_dict, "PlatinumFoil"],
	],
	"CostMul": 1.2,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "RareEarthSludge",
	"Label": ["RareEarthSludge", "parts"],
	"RequiredResearch": ["SulfuricAcid"],
	"Levels": [4,4],
	"Unlocks": [
		["ChemicalBath" + r_dict, "RareEarthSludge"],
		["ChemicalBath" + r_dict, "CinnabarImpureOreGravel"],
		["Hand" + r_dict, "YttriumWire"],
		[assembler_r_dict, "YttriumWire2"],
	],
	"MainResearch": True,
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumCore",
	"Label": ["QuantumCore", "parts"],
	"RequiredResearch": ["Processor", "RareEarthSludge"],
	"Levels": [4,4],
	"Unlocks": [["Hand" + r_dict, "QuantumCore"],[assembler_r_dict, "QuantumCore"]],
	"MainResearch": True,
	"CostMul":2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumCircuit",
	"Label": ["QuantumCircuit", "parts"],
	"RequiredResearch": ["QuantumCore"],
	"Levels": [5,5],
	"Unlocks": [["Hand" + r_dict, "QuantumCircuit"],[assembler_r_dict, "QuantumCircuit"]],
	"MainResearch": True,
	"CostMul": 0.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumCircuit2",
	"Label": ["TwoWorldsFormat", "common", ["QuantumCircuit", "parts"], ["II", "common"]],
	"RequiredResearch": ["QuantumCircuit"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "QuantumCircuit2"]],
	"MainResearch": False,
	"CostMul": 1,
})
append_levels({
	"Class": research_recipe,
	"Name": "ProductivityModule",
	"Label": ["ProductivityModule", "parts"],
	"RequiredResearch": ["Assembler"],
	"Levels": [3,3],
	"Unlocks": [[assembler_r_dict, "ProductivityModule"]],
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "ProductivityModule2",
	"Label": ["ProductivityModule2", "parts"],
	"RequiredResearch": ["ProductivityModule", "Processor2"],
	"Levels": [4,4],
	"Unlocks": [[assembler_r_dict, "ProductivityModule2"]],
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "ProductivityModule3",
	"Label": ["ProductivityModule3", "parts"],
	"RequiredResearch": ["ProductivityModule2", "QuantumCircuit"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "ProductivityModule3"]],
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "DecisionResonator",
	"Label": ["DecisionResonator", "parts"],
	"RequiredResearch": ["QuantumCircuit"],
	"Levels": [5,5],
	"Unlocks": [["Hand" + r_dict, "DecisionResonator"]],
	"MainResearch": True,
	"CostMul":0.75,
})
append_levels({
	"Class": research_recipe,
	"Name": "DecisionResonator2",
	"Label": ["TwoWorldsFormat", "common", ["DecisionResonator", "parts"], ["II", "common"]],
	"RequiredResearch": ["DecisionResonator"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "DecisionResonator2"]],
	"CostMul":1.0,
})
append_levels({
	"Class": research_recipe,
	"Name": "DecisionResonator3",
	"Label": ["TwoWorldsFormat", "common", ["DecisionResonator", "parts"], ["III", "common"]],
	"RequiredResearch": ["DecisionResonator2"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "DecisionResonator3"]],
	"CostMul":2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "DecisionResonator4",
	"Label": ["TwoWorldsFormat", "common", ["DecisionResonator", "parts"], ["IV", "common"]],
	"RequiredResearch": ["DecisionResonator3", "DopedSiliconWafer"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "DecisionResonator4"]],
	"CostMul":5.0,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumProcessor",
	"Label": ["QuantumProcessor", "parts"],
	"RequiredResearch": ["DecisionResonator"],
	"Levels": [5,5],
	"Unlocks": [["Hand" + r_dict, "QuantumProcessor"],[assembler_r_dict, "QuantumProcessor"]],
	"MainResearch": True,
	"CostMul":2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumProcessor2",
	"Label": ["TwoWorldsFormat", "common", ["QuantumProcessor", "parts"], ["II", "common"]],
	"RequiredResearch": ["QuantumProcessor"],
	"Levels": [5,5],
	"Unlocks": [[assembler_r_dict, "QuantumProcessor2"]],
	"CostMul":5,
})
append_levels({
	"Class": research_recipe,
	"Name": "BrainMatrix",
	"Label": ["BrainMatrix", "parts"],
	"RequiredResearch": ["QuantumProcessor"],
	"Levels": [6,6],
	"Unlocks": [["Hand" + r_dict, "BrainMatrix"]],
	"MainResearch": True,
	"CostMul":1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumBrain",
	"Label": ["QuantumBrain", "parts"],
	"RequiredResearch": ["BrainMatrix"],
	"Levels": [6,6],
	"Unlocks": [["Hand" + r_dict, "QuantumBrain"]],
	"MainResearch": True,
	"CostMul":2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "QuantumBrain2",
	"Label": ["TwoWorldsFormat", "common", ["QuantumBrain", "parts"],["II", "common"]],
	"RequiredResearch": ["QuantumBrain", "UltimateCatalyst"],
	"Levels": [6,6],
	"Unlocks": [[assembler_r_dict, "QuantumBrain2"]],
	"MainResearch": True,
	"CostMul":5,
})
append_levels({
	"Class": research_recipe,
	"Name": "IndustrialChemReactor",
	"Label": ["IndustrialChemReactor", "machines"],
	"RequiredResearch": ["ElectricEngine"],
	"Unlocks": [["Hand" + r_dict, "%Material%IndustrialChemReactor"] ],
	"Levels": [3,7],
	"MainResearchArr": [True, True, False, False, False, False],
})
append_levels({
	"Class": research_recipe,
	"Name": "Catalyst",
	"Label": ["Catalyst", "parts"],
	"RequiredResearch": ["IndustrialChemReactor"],
	"Unlocks": [["Hand" + r_dict, "Catalyst"]],
	"Levels": [3,3],
	"MainResearch": True,
	"CostMul": 1.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "Catalyst2",
	"Label": ["TwoWorldsFormat", "common", ["Catalyst", "parts"],["II", "common"]],
	"RequiredResearch": ["Catalyst"],
	"Unlocks": [[assembler_r_dict, "Catalyst2"]],
	"Levels": [3,3],
	"CostMul": 3,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "FuelChemistry",
	"Label": ["FuelChemistry", "researches"],
	"RequiredResearch": ["Catalyst"],
	"Unlocks": [
		[ic_reactor_r_dict, "HydrocarbonBlend"],
		[ic_reactor_r_dict, "OxidizerBlend"],
		[ic_reactor_r_dict, "RocketFuel"],
	],
	"Levels": [3,3],
})
append_levels({
	"Class": research_recipe,
	"Name": "FuelChemistry2",
	"Label": ["TwoWorldsFormat", "common", ["FuelChemistry", "researches"], ["II", "common"]],
	"RequiredResearch": ["FuelChemistry", "NitricAcid"],
	"Unlocks": [[ic_reactor_r_dict, "HighCetaneDiesel"]],
	"Levels": [4,4],
})
append_levels({
	"Class": research_recipe,
	"Name": "FuelChemistry3",
	"Label": ["TwoWorldsFormat", "common", ["FuelChemistry", "researches"], ["III", "common"]],
	"RequiredResearch": ["FuelChemistry2", "IndustrialChemReactor2"],
	"Unlocks": [[ic_reactor_r_dict, "Superfuel"]],
	"Levels": [5,5],
})
append_levels({
	"Class": research_recipe,
	"Name": "FuelChemistry4",
	"Label": ["TwoWorldsFormat", "common", ["FuelChemistry", "researches"], ["IV", "common"]],
	"RequiredResearch": ["FuelChemistry3", "UltimateCatalyst"],
	"Unlocks": [
		[ic_reactor_r_dict, "HydrocarbonBlend2"],
		[ic_reactor_r_dict, "OxidizerBlend2"],
		[ic_reactor_r_dict, "RocketFuel2"],
		[ic_reactor_r_dict, "Superfuel2"],
	],
	"Levels": [6,6],
})
append_levels({
	"Class": research_recipe,
	"Name": "Sifter",
	"Label": ["Sifter", "machines"],
	"RequiredResearch": ["ElectricEngine"],
	"Unlocks": [["Hand" + r_dict, "%Material%Sifter"] ],
	"Levels": [3,7],
	
})
append_levels({
	"Class": research_recipe,
	"Name": "FastSifting",
	"Label": ["FastSifting", "researches"],
	"RequiredResearch": ["Sifter2"],
	"Unlocks": [
		["Sifter" + r_dict, "MalachiteOreImpureGravelDense"],
		["Sifter" + r_dict, "RubyOreImpureGravelDense"],
		["Sifter" + r_dict, "ThorianiteOreImpureGravelDense"],
	],
	"Levels": [5, 5],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Separator",
	"Label": ["Separator", "machines"],
	"RequiredResearch": ["ElectricEngine"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Separator"] ],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "BasicFrame",
	"Label": ["BasicFrame", "parts"],
	"RequiredResearch": ["SteelProduction"],
	"Unlocks": [["Hand" + r_dict, "BasicFrame"] ],
	"Levels": [2,2],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "ReinforcedFrame",
	"Label": ["ReinforcedFrame", "parts"],
	"RequiredResearch": ["AluminiumProduction"],
	"Unlocks": [["Hand" + r_dict, "ReinforcedFrame"] ],
	"Levels": [3,3],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "ModularFrame",
	"Label": ["ModularFrame", "parts"],
	"RequiredResearch": ["StainlessSteelProduction"],
	"Unlocks": [["Hand" + r_dict, "ModularFrame"] ],
	"Levels": [4,4],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "BasicCoil",
	"Label": ["BasicCoil", "parts"],
	"RequiredResearch": ["SteelProduction"],
	"Unlocks": [["Hand" + r_dict, "BasicCoil"], [assembler_r_dict, "BasicCoil"]],
	"Levels": [2,2],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "AdvancedCoil",
	"Label": ["AdvancedCoil", "parts"],
	"RequiredResearch": ["StainlessSteelProduction"],
	"Unlocks": [["Hand" + r_dict, "AdvancedCoil"], [assembler_r_dict, "AdvancedCoil"]],
	"Levels": [4,4],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "PowerCoil",
	"Label": ["PowerCoil", "parts"],
	"RequiredResearch": ["Processor"],
	"Unlocks": [["Hand" + r_dict, "PowerCoil"], [assembler_r_dict, "PowerCoil"]],
	"Levels": [5,5],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "ElectricEngine",
	"Label": ["ElectricEngine", "machines"],
	"RequiredResearch": ["SteelProduction"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%ElectricEngine"] ],
	"MainResearchArr": [True, True, False, False, False, False, False],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "WindTurbine",
	"Label": ["WindTurbine", "machines"],
	"RequiredResearch": ["ElectricEngine"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%WindTurbine"], ["Hand" + r_dict, "%Material%Alternator"], [assembler_r_dict, "%Material%Alternator"]],
	"CostMul": 2,
})
append_levels({
	"Class": research_recipe,
	"Name": "Generator",
	"Label": ["Generator", "machines"],
	"RequiredResearch": ["ElectricEngine1"],
	"Levels": [3,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Generator"]],
	"MainResearchArr": [True, False, False, False, False, False, False],
	"CostMul": 2.5,
})
append_levels({
	"Class": research_recipe,
	"Name": "SteamTurbine",
	"Label": ["SteamTurbine", "machines"],
	"RequiredResearch": ["Generator", "Boiler1"],
	"Levels": [3,7],
	"Unlocks": [["Hand" + r_dict, "%Material%SteamTurbine"] ],
	"MainResearchArr": [True, False, False, False, False, False, False],
	"CostMul": 1.0,
})
append_levels({
	"Class": research_recipe,
	"Name": "OreWasher",
	"Label": ["OreWasher", "machines"],
	"Levels": [2,7],
	"RequiredResearch": ["Separator"],
	"Unlocks": [["Hand" + r_dict, "%Material%OreWasher"] ],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Mixer",
	"Label": ["Mixer", "machines"],
	"RequiredResearch": ["OreWasher", "Electrolyzer"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Mixer"] ],
	"MainResearch": True,

})
append_levels({
	"Class": research_recipe,
	"Name": "FuelBriquette",
	"Label": ["FuelBriquette", "parts"],
	"RequiredResearch": ["Mixer"],
	"Levels": [2,2],
	"Unlocks": [["Mixer" + r_dict, "FuelBriquette"]],
})
append_levels({
	"Class": research_recipe,
	"Name": "ChemicalBath",
	"Label": ["ChemicalBath", "machines"],
	"RequiredResearch": ["IndustrialChemReactor"],
	"Levels": [3,7],
	"Unlocks": [["Hand" + r_dict, "%Material%ChemicalBath"] ],
	"MainResearch": True,
	"CostMul":5,
})
append_levels({
	"Class": research_recipe,
	"Name": "FractionatingColumn",
	"Label": ["FractionatingColumn", "machines"],
	"RequiredResearch": ["FuelChemistry"],
	"Levels": [4,7],
	"Unlocks": [["Hand" + r_dict, "%Material%FractionatingColumn"] ],
	
})
append_levels({
	"Class": research_recipe,
	"Name": "CombustionEngine",
	"Label": ["CombustionEngine", "machines"],
	"RequiredResearch": ["Catalyst"],
	"Levels": [4,7],
	"Unlocks": [["Hand" + r_dict, "%Material%CombustionEngine"] ],
	
})
append_levels({
	"Class": research_recipe,
	"Name": "AdvancedAlloys",
	"Label": ["AdvancedAlloys", "researches"],
	"RequiredResearch": ["Mixer", "AluminiumProduction", "Separator"],
	"Unlocks": [["Mixer" + r_dict, "SSCraft"],["Mixer" + r_dict, "SSCraft2"]],
	"Levels": [4,4],
	"MainResearch": True,
	"CostMul": 0.5
})
append_levels({
	"Class": research_recipe,
	"Name": "StainlessSteelProduction",
	"Label": ["StainlessSteelProduction", "researches"],
	"RequiredResearch": ["AdvancedAlloys"],
	"Unlocks": get_parts_unlocks(tier_material[4]) + [],
	"Levels": [4,4],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "BatteryBox",
	"Label": ["BatteryBox", "machines"],
	"RequiredResearch": ["AluminiumProduction"],
	"Levels": [3,7],
	"Unlocks": [["Hand" + r_dict, "%Material%BatteryBox"] ],
	"MainResearch": True,
	"CostMuls": [5, 1, 1, 1, 1],
})
append_levels({
	"Class": research_recipe,
	"Name": "PowerTower",
	"Label": ["PowerTower", "machines"],
	"RequiredResearch": ["BatteryBox"],
	"Unlocks": [["Hand" + r_dict, "PowerTower"]],
	"Levels": [3,3],
})
append_levels({
	"Class": research_recipe,
	"Name": "PowerPylon",
	"Label": ["PowerPylon", "machines"],
	"RequiredResearch": ["AdvancedCoil"],
	"Unlocks": [["Hand" + r_dict, "PowerPylon"]],
	"Levels": [4,4],
})
append_levels({
	"Class": research_recipe,
	"Name": "CarbonFiber",
	"Label": ["CarbonFiber", "parts"],
	"RequiredResearch": ["PyrolysisUnit", "IndustrialChemReactor1"],
	"Unlocks": [["PyrolysisUnit"+r_dict,"CarbonFiber"], [ic_reactor_r_dict, "CarbonPrecursor"]],
	"Levels": [5,5],
	"MainResearch": True,
	"CostMul": 0.3,
})
append_levels({
	"Class": research_recipe,
	"Name": "CarbonFiberSheet",
	"Label": ["CarbonFiberSheet", "parts"],
	"RequiredResearch": ["CarbonFiber"],
	"Unlocks": [["Hand"+r_dict,"CarbonFiberSheet"]],
	"Levels": [5,5],
	"MainResearch": True,
	"CostMul": 0.6,
})
append_levels({
	"Class": research_recipe,
	"Name": "KrollProcess",
	"Label": ["KrollProcess", "researches"],
	"RequiredResearch": ["IndustrialSmelting"],
	"Unlocks": [["IndustrialSmelter"+r_dict,"SpongeToPlate"],["IndustrialChemReactor" + r_dict, "TitaniumSponge"],["IndustrialChemReactor" + r_dict, "TitaniumTetrachloride"],["Mixer" + r_dict, "PreparedTitaniumOxideCraft"],["ChemicalBath" + r_dict, "BauxiteImpureOreGravel"]],
	"Levels": [5,5],
	"MainResearch": True,
	"CostMul": 0.5,
	
})
append_levels({
	"Class": research_recipe,
	"Name": "TitaniumProduction",
	"Label": ["TitaniumProduction", "researches"],
	"RequiredResearch": ["KrollProcess"],
	"Unlocks": get_parts_unlocks(tier_material[5]),
	"Levels": [5,5],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "IndustrialBoiler",
	"Label": ["IndustrialBoiler", "machines"],
	"RequiredResearch": ["TitaniumProduction"],
	"Unlocks": [["Hand" + r_dict, "%Material%IndustrialBoiler"]],
	"Levels": [5,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "IndustrialSteamTurbine",
	"Label": ["IndustrialSteamTurbine", "machines"],
	"RequiredResearch": ["IndustrialBoiler"],
	"Unlocks": [["Hand" + r_dict, "%Material%IndustrialSteamTurbine"]],
	"Levels": [5,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "IndustrialGenerator",
	"Label": ["IndustrialGenerator", "machines"],
	"RequiredResearch": ["IndustrialSteamTurbine"],
	"Unlocks": [["Hand" + r_dict, "%Material%IndustrialGenerator"]],
	"Levels": [5,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "Polyethylene",
	"Label": ["PolyethyleneSheet", "parts"],
	"RequiredResearch": ["IndustrialChemReactor"],
	"Levels": [3,3],
	"Unlocks": [[ic_reactor_r_dict, "PolyethyleneSheet"]],
	"MainResearch": True,
	"CostMul": 1.25
})
append_levels({
	"Class": research_decoration,
	"Name": "PlasticBlock",
	"Label": ["PlasticBlock", "misc"],
	"RequiredResearch": ["Polyethylene"],
	"Decorations": ["PlasticBlock"],
	"Levels": [3,3],
})
append_levels({
	"Class": research_recipe,
	"Name": "CrudeTantalum",
	"Label": ["CrudeTantalum", "researches"],
	"RequiredResearch": ["Polyethylene"],
	"Levels": [5,5],
	"Unlocks": [
		["IndustrialSmelter" + r_dict, "TantalumDust"],
		["IndustrialSmelter" + r_dict, "TantalumSludge"],
		["Hand" + r_dict, "TantalumWire"],
		[assembler_r_dict, "TantalumWire2"],
		["Hand" + r_dict, "TantalumFoil"],
		[assembler_r_dict, "TantalumFoil"],
	],
	"CostMul": 2.5
})
append_levels({
	"Class": research_recipe,
	"Name": "CompositePlate",
	"Label": ["CompositePlate", "parts"],
	"RequiredResearch": ["TitaniumProduction", "CarbonFiberSheet", "Polyethylene"],
	"Levels": [6,6],
	"Unlocks": [[assembler_r_dict, "CompositePlate"]] + get_parts_unlocks(tier_material[6]),
	"MainResearch": True,
	"CostMul": 2.25
})
append_levels({
	"Class": research_recipe,
	"Name": "CompositePlate2",
	"Label": ["TwoWorldsFormat", "common", ["CompositePlate", "parts"], ["II", "common"]],
	"RequiredResearch": ["CompositePlate"],
	"Levels": [6,6],
	"Unlocks": [[assembler_r_dict, "CompositePlate2"]],
	"MainResearch": True,
	"CostMul": 5
})
append_levels({
	"Class": research_recipe,
	"Name": "PlatinumReflector",
	"Label": ["PlatinumReflector", "parts"],
	"RequiredResearch": ["PlatinumSolution"],
	"Unlocks": [["Hand" + r_dict, "PlatinumReflector"]],
	"Levels": [6,6],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "FusionReactor",
	"Label": ["FusionReactor", "machines"],
	"RequiredResearch": ["CompositePlate", "PlatinumReflector"],
	"Unlocks": [["Hand" + r_dict, "%Material%FusionReactor"] ],
	"Levels": [6,7],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "FusionReaction",
	"Label": ["FusionReaction", "researches"],
	"RequiredResearch": ["FusionReactor"],
	"Unlocks": [[ic_reactor_r_dict, "SynthesisCell"], ["FusionReactor" + r_dict, "HotNeutroniumPlate1"], [ic_reactor_r_dict, "NeutroniumPlate"]],
	"Levels": [6,6],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "NeutroniumProduction",
	"Label": ["NeutroniumProduction", "researches"],
	"RequiredResearch": ["FusionReaction"],
	"Unlocks": get_parts_unlocks(tier_material[7]),
	"Levels": [6,6],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "UltimateCatalyst",
	"Label": ["UltimateCatalyst", "parts"],
	"RequiredResearch": ["NeutroniumProduction"],
	"Unlocks": [["Hand" + r_dict, "UltimateCatalyst"]],
	"Levels": [6,6],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "NeutroniumProduction2",
	"Label": ["TwoWorldsFormat", "common", ["NeutroniumProduction", "researches"], ["II", "common"]],
	"RequiredResearch": ["UltimateCatalyst"],
	"Unlocks": [["FusionReactor" + r_dict, "HotNeutroniumPlate2"]],
	"Levels": [6,6],
	"CostMul": 2
})
append_levels({
	"Class": research_recipe,
	"Name": "SatelliteAntenna",
	"Label": ["SatelliteAntenna", "parts"],
	"RequiredResearch": ["Processor"],
	"Unlocks": [["Hand" + r_dict, "SatelliteAntenna"]],
	"Levels": [3,3],
	"MainResearch": True,
})
for tier in range(8):
	append_levels({
		"Class": "StaticResearchMilestone",
		"Name": "PortalTier" + str(tier),
		"Label": ["machines_label_format", "common", [tier_material[tier], "common"], ["Portal", "machines"]],
		"DescriptionParts": [["Portal", "description"]],
		"Image": "T_Portal",
		"Recipe": ["PortalStage" + r_dict, "PortalStage" + str(tier)],
		"Levels": [tier, tier],
		"CostExact": 0,
	})
append_levels({
	"Class": research_recipe,
	"Name": "FissionReactor",
	"Label": ["FissionReactor", "machines"],
	"RequiredResearch": ["UraniumCell"],
	"Levels": [5,7],
	"Unlocks": [["Hand" + r_dict, "%Material%FissionReactor"] ],
})
append_levels({
	"Class": research_recipe,
	"Name": "Riteg",
	"Label": ["Riteg", "machines"],
	"RequiredResearch": ["FissionReactor"],
	"Levels": [5,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Riteg"] ],
	"CostMul": 3.5
})
append_levels({
	"Class": research_recipe,
	"Name": "UraniumCell",
	"Label": ["UraniumCell", "parts"],
	"RequiredResearch": ["TitaniumProduction"],
	"Levels": [5,5],
	"Unlocks": [
		["Hand" + r_dict, "UraniumCell"],
		[assembler_r_dict, "Cell2"],
	],
})
append_nuclear([7,-7], append_levels, researches)
append_levels({
	"Class": research_recipe,
	"Name": "IndustrialSmelting",
	"Label": ["IndustrialSmelting", "researches"],
	"RequiredResearch": ["StainlessSteelProduction"],
	"Levels": [4,7],
	"Unlocks": [["Hand" + r_dict, "%Material%IndustrialSmelter"] ],
	"MainResearch": True,
	"CostMul": 3,
})
append_levels({
	"Class": research_recipe,
	"Name": "IndustrialSteelProduction",
	"Label": ["IndustrialSteelProduction", "researches"],
	"RequiredResearch": ["IndustrialSmelting"],
	"Levels": [4,4],
	"Unlocks": [["IndustrialSmelter" + r_dict, "Steel"]],
	"CostMul":2,
})
append_levels({
	"Class": research_recipe,
	"Name": "Fermentation",
	"Label": ["Fermentation", "researches"],
	"Levels": [3,7],
	"RequiredResearch": ["ElectricEngine"],
	"Unlocks": [["Hand" + r_dict, "%Material%Fermenter"] ],
})
append_levels({
	"Class": research_recipe,
	"Name": "Monitor",
	"Label": ["Monitor", "machines"],
	"Levels": [4,4],
	"RequiredResearch": ["StainlessSteelProduction"],
	"Unlocks": [["Hand" + r_dict, tier_material[4] + "Monitor"]],
})
append_levels({
	"Class": research_recipe,
	"Name": "Assembler",
	"Label": ["Assembler", "machines"],
	"RequiredResearch": ["AdvancedCircuit", "Transistor"],
	"Unlocks": [["Hand" + r_dict, "%Material%Assembler"]],
	"UnlockFirst": [[assembler_r_dict, "AdvancedCircuit2"]],
	"Levels": [3,7],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "Constructor",
	"Label": ["Constructor", "machines"],
	"RequiredResearch": ["Automatization"],
	"Unlocks": [["Hand" + r_dict, "%Material%Constructor"]],
	"Levels": [1, 7],
	"CostMul": 0.5,
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "BigMonitor",
	"Label": ["BigMonitor", "machines"],
	"RequiredResearch": ["Monitor"],
	"Unlocks": [["Hand" + r_dict, tier_material[5] + "BigMonitor"]],
	"Levels": [4,4],
})
append_levels({
	"Class": research_recipe,
	"Name": "HugeMonitor",
	"Label": ["HugeMonitor", "machines"],
	"RequiredResearch": ["BigMonitor"],
	"Unlocks": [["Hand" + r_dict, tier_material[6] + "HugeMonitor"]],
	"Levels": [5,5],
})
append_levels({
	"Class": research_recipe,
	"Name": "PyrolysisUnit",
	"Label": ["PyrolysisUnit", "machines"],
	"RequiredResearch": ["Mixer"],
	"Unlocks": [["Hand" + r_dict, "%Material%PyrolysisUnit"] ],
	"Levels": [4,7],
	"MainResearch": True,
})
append_levels({
	"Class": research_recipe,
	"Name": "PreciseTemperaturePyrolysis",
	"Label": ["PreciseTemperaturePyrolysis", "researches"],
	"RequiredResearch": ["PyrolysisUnit"],
	"Unlocks": [["PyrolysisUnit" + r_dict, f"RawOil{i}"] for i in range(len(oil_crack_array(0)))],
	"Levels": [4,4]
})	
append_levels({
	"Class": research_decoration,
	"Name": "DecorativeWood",
	"RequiredResearch": ["Bricks"],
	"Label": ["DecorativeWood", "researches"],
	"Decorations": ["WoodenPlanks"],
	"Levels": [1,1],
})
append_levels({
	"Class": research_decoration,
	"Name": "Door",
	"RequiredResearch": ["DecorativeWood"],
	"Label": ["DecorativeWood", "researches"],
	"Decorations": ["Door"],
	"Levels": [1,1],
	"CostMul": 2.0,
})
append_levels({
	"Class": research_decoration,
	"Name": "MetalDoors",
	"Label": ["MetalDoors", "researches"],
	"RequiredResearch": ["Door", "SteelProduction"],
	"Decorations": ["SlidingDoor", "LiftDoor"],
	"Levels": [2,2],
})
append_levels({
	"Class": research_decoration,
	"Name": "DecorativeWood2",
	"Label": ["TwoWorldsFormat", "common", ["DecorativeWood", "researches"], [level_labels[1], "common"]],
	"RequiredResearch": ["DecorativeWood"],
	"Decorations": ["Ladder", "Rack"],
	"Levels": [2,2],
})
append_levels({
	"Class": research_decoration,
	"Name": "DecorativeWood4",
	"Label": ["TwoWorldsFormat", "common", ["DecorativeWood", "researches"], [level_labels[3], "common"]],
	"RequiredResearch": ["DecorativeWood2"],
	"Decorations": ["CopperChair"],
	"Levels": [3,3],
})
append_levels({
	"Class": research_decoration,
	"Name": "DecorativeWood3",
	"Label": ["TwoWorldsFormat", "common", ["DecorativeWood", "researches"], [level_labels[2], "common"]],
	"RequiredResearch": ["DecorativeWood2", "AdvancedSmelting"],
	"Decorations": ["Window"],
	"Levels": [3,3],
})
append_levels({
	"Class": research_decoration,
	"Name": "DecorativePlastic",
	"Label": ["DecorativePlastic", "researches"],
	"RequiredResearch": ["IndustrialChemReactor", "PyrolysisUnit", "DecorativeWood3"],
	"Decorations": ["PlasticWindow"],
	"Levels": [4,4],
})
append_levels({
	"Class": research_recipe,
	"Name": "CopperLamp",
	"Label": ["machines_label_format", "common", ["Copper", "common"], ["Lamp", "machines"]],
	"RequiredResearch": ["Triod"],
	"Levels": [1,1],
	"Unlocks": [["Hand" + r_dict, "CopperLamp"]],
	"CostMul": 0.1,
})
append_levels({
	"Class": research_recipe,
	"Name": "Lamp",
	"Label": ["Lamp", "machines"],
	"RequiredResearch": ["CopperLamp"],
	"Levels": [2,7],
	"Unlocks": [["Hand" + r_dict, "%Material%Lamp"] ],
	"CostMul": 0.1,
})
append_levels({
	"Class": research_recipe,
	"Name": "CopperWallLamp",
	"Label": ["machines_label_format", "common", ["Copper", "common"], ["WallLamp", "machines"]],
	"RequiredResearch": ["CopperLamp"],
	"Levels": [1,1],
	"Unlocks": [["Hand" + r_dict, "CopperWallLamp"]],
	"CostMul": 0.1,
})
append_levels({
	"Class": research_recipe,
	"Name": "SteelWallLamp",
	"Label": ["machines_label_format", "common", ["Steel", "common"], ["WallLamp", "machines"]],
	"RequiredResearch": ["Spotlight"],
	"Levels": [2,2],
	"Unlocks": [["Hand" + r_dict, "SteelWallLamp"]],
	"CostMul": 0.1,
})
append_levels({
	"Class": research_recipe,
	"Name": "StainlessSteelWallLamp",
	"Label": ["machines_label_format", "common", ["StainlessSteel", "common"], ["WallLamp", "machines"]],
	"RequiredResearch": ["AdvancedNightVision"],
	"Levels": [4,4],
	"Unlocks": [["Hand" + r_dict, "StainlessSteelWallLamp"]],
	"CostMul": 0.1,
})
append_levels({
	"Class": research_recipe,
	"Name": "Flashlight",
	"Label": ["Flashlight", "misc"],
	"RequiredResearch": ["Lamp"],
	"Unlocks": [["Hand" + r_dict, "Flashlight"]],
	"Levels": [2,2],
})
append_levels({
	"Class": research_recipe,
	"Name": "Spotlight",
	"Label": ["Spotlight", "misc"],
	"RequiredResearch": ["Lamp", "Circuit"],
	"Unlocks": [["Hand" + r_dict, "Spotlight"]],
	"Levels": [2,2],
})
append_levels({
	"Class": research_recipe,
	"Name": "Extension",
	"Label": ["Extension", "machines"],
	"RequiredResearch": ["SteelMacerator"],
	"Unlocks": [["Hand" + r_dict, "Extension"]],
	"Levels": [2,2],
})
append_levels({
	"Class": research_recipe,
	"Name": "Radio",
	"Label": ["Radio", "machines"],
	"RequiredResearch": ["Triod"],
	"Unlocks": [["Hand" + r_dict, "%Material%Radio"]],
	"Levels": [1,1],
})
append_levels({
	"Class": research_recipe,
	"Name": "NightVision",
	"Label": ["NightVision", "misc"],
	"RequiredResearch": ["Flashlight"],
	"Unlocks": [["Hand" + r_dict, "NightVision"]],
	"Levels": [3,3],
})
append_levels({
	"Class": research_recipe,
	"Name": "AdvancedNightVision",
	"Label": ["AdvancedNightVision", "misc"],
	"RequiredResearch": ["NightVision"],
	"Unlocks": [["Hand" + r_dict, "AdvancedNightVision"]],
	"Levels": [4,4],
})
append_levels({
	"Class": research_recipe,
	"Name": "Sign",
	"Label": ["Sign", "machines"],
	"RequiredResearch": ["Lamp"],
	"Unlocks": [["Hand" + r_dict, "%Material%Sign"] ],
	"Levels": [0,7],
})
append_levels({
	"Class": research_recipe,
	"Name": "AdvancedSign",
	"Label": ["AdvancedSign", "machines"],
	"RequiredResearch": ["Sign"],
	"Unlocks": [["Hand" + r_dict, "%Material%AdvancedSign"] ],
	"Levels": [2,7]
})
	
def recipe_io_items(recipe, key):
	block = recipe.get(key) if isinstance(recipe, dict) else None
	if not isinstance(block, dict):
		return []
	return [item["Name"] for item in block.get("Items", []) if isinstance(item, dict) and "Name" in item]

def recipe_inputs(recipe):
	return [item["Name"] for item in recipe.get("Input", {}).get("Items", []) if item.get("Count", 1) > 0]

def recipe_products(recipe):
	outputs = recipe_io_items(recipe, "Output")
	if not outputs and not recipe_inputs(recipe):
		return [recipe["Name"]]
	return outputs

def unlock_key(unlock):
	if isinstance(unlock, list) and len(unlock) >= 2:
		return unlock[0] + ":" + unlock[1]
	return None

def generated_recipes():
	recipes = {}
	used_in = {}
	world_drops = set()
	for data in get_generated_files().values():
		for obj in data.get("Objects", []) if isinstance(data, dict) else []:
			if obj.get("Class") == r_dict:
				for recipe in obj.get("Recipes", []):
					recipes[obj["Name"] + ":" + recipe["Name"]] = (obj["Name"], recipe)
				used_in.setdefault(obj["Name"], []).extend(use["Item"] for use in obj.get("UsedIn", []))
			elif obj.get("Class") == "StaticProp":
				minable = obj.get("Minable")
				if isinstance(minable, dict) and minable.get("Minable") is not False and "Result" in minable:
					world_drops.add(minable["Result"])
	return recipes, used_in, world_drops

def add_ingredient_required_research(research_entries):
	recipes, used_in, world_drops = generated_recipes()

	unlockers = {}
	def add_unlocker(unlock, gate):
		key = unlock_key(unlock)
		if key:
			gates_of = unlockers.setdefault(key, [])
			if gate not in gates_of:
				gates_of.append(gate)
	for research in research_entries:
		for unlock in research.get("Unlocks", []):
			add_unlocker(unlock, frozenset([research["Name"]]))
		for version in research.get("Versions", []):
			for unlock in version.get("Unlocks", []):
				add_unlocker(unlock, frozenset([research["Name"], version["Technology"]]))

	graph = {}
	for research in research_entries:
		graph[research["Name"]] = list(research.get("RequiredResearch", []))

	def ancestors_of(start):
		found, stack = set(), list(graph.get(start, []))
		while stack:
			node = stack.pop()
			if node not in found:
				found.add(node)
				stack.extend(graph.get(node, []))
		return found

	initial_ancestors = {name: ancestors_of(name) for name in graph}
	complexity = {research["Name"]: research.get("Complexity", 0) for research in research_entries}
	costs = {}
	def cost(gate):
		if gate not in costs:
			found = set(gate)
			for name in gate:
				found |= initial_ancestors.get(name, set())
			costs[gate] = (sum(complexity.get(name, 0) for name in found), len(found))
		return costs[gate]

	producers = {}
	consumed = set()
	for key, (_, recipe) in recipes.items():
		for item in recipe_products(recipe):
			producers.setdefault(item, []).append(key)
		consumed.update(recipe_inputs(recipe))

	gates = {item: frozenset() for item in world_drops | {"Hand"} | (consumed - set(producers))}

	def machine_gate(dictionary):
		options = [gates[machine] for machine in used_in.get(dictionary, []) if machine in gates]
		return min(options, key=cost) if options else None

	def recipe_gate(key):
		dictionary, recipe = recipes[key]
		machine = machine_gate(dictionary)
		if machine is None:
			return None
		if key in unlockers:
			return machine | min(unlockers[key], key=cost)
		parts = [gates.get(item) for item in recipe_inputs(recipe)]
		if None in parts:
			return None
		return machine.union(*parts)

	settled = False
	while not settled:
		settled = True
		for key in recipes:
			gate = recipe_gate(key)
			if gate is None:
				continue
			for item in recipe_products(recipes[key][1]):
				if item not in gates or cost(gate) < cost(gates[item]):
					gates[item] = gate
					settled = False

	def satisfied(reached, item):
		for key in producers.get(item, []):
			dictionary, recipe = recipes[key]
			machine = machine_gate(dictionary)
			if machine is None or not machine <= reached:
				continue
			if key in unlockers:
				if any(gate <= reached for gate in unlockers[key]):
					return True
				continue
			parts = [gates.get(other) for other in recipe_inputs(recipe)]
			if None not in parts and all(part <= reached for part in parts):
				return True
		return False

	for research in research_entries:
		name = research["Name"]
		required = research.setdefault("RequiredResearch", [])
		reached = ancestors_of(name) | {name}
		for unlock in research.get("Unlocks", []) + ([research["Recipe"]] if "Recipe" in research else []):
			entry = recipes.get(unlock_key(unlock))
			if not entry:
				continue
			for item in recipe_inputs(entry[1]):
				gate = gates.get(item)
				if not gate or gate <= reached or satisfied(reached, item):
					continue
				for dep in sorted(gate - reached):
					if name in ancestors_of(dep):
						continue
					required.append(dep)
					graph[name].append(dep)
					reached |= {dep} | ancestors_of(dep)

def build_research_graph(research_entries):
	research_map = {}
	for research in research_entries:
		name = research.get("Name")
		if name:
			research_map[name] = research
	
	graph = {}
	for name, research in research_map.items():
		required = research.get("RequiredResearch", [])
		graph[name] = [dep for dep in required if isinstance(dep, str) and dep]
	
	return graph

def build_reachable_cache(graph):
	reachable_cache = {}
	
	def visit(node, visiting):
		if node in reachable_cache:
			return reachable_cache[node]
		if node in visiting:
			return set()
		visiting.add(node)
		reachable = set()
		for neighbor in graph.get(node, []):
			reachable.add(neighbor)
			reachable.update(visit(neighbor, visiting))
		visiting.remove(node)
		reachable_cache[node] = reachable
		return reachable
	
	for node in graph:
		visit(node, set())
	
	return reachable_cache

def remove_redundant_required_research(research_entries):
	graph = build_research_graph(research_entries)
	reachable_cache = build_reachable_cache(graph)
	
	for research in research_entries:
		required = research.get("RequiredResearch", [])
		if not required:
			continue
		
		unique_required = []
		seen = set()
		for dep in required:
			if dep not in seen:
				unique_required.append(dep)
				seen.add(dep)
		
		redundant = set()
		for dep in unique_required:
			for other in unique_required:
				if dep == other:
					continue
				if dep in reachable_cache.get(other, set()):
					redundant.add(dep)
					break
		
		if redundant:
			research["RequiredResearch"] = [dep for dep in unique_required if dep not in redundant]
		else:
			research["RequiredResearch"] = unique_required

replace_level_requirements()
add_ingredient_required_research(researches)
remove_redundant_required_research(researches)

data = {
	"Objects": researches
}

write_file("Generated/Researches/basic.json", data)

legacy_levels.update({"Lamp" + (str(level) if level else ""): [lamp] for level, lamp in enumerate(legacy_lamps)})
unknown_legacy = sorted({name for names in legacy_levels.values() for name in names} - {research["Name"] for research in researches})
if unknown_legacy:
	raise Exception(f"Researches: 0.22 levels lead to unknown researches {unknown_legacy}")
write_file("Generated/Researches/legacy.json", {
	"Objects": [{"Class": "StaticLegacyLevels", "Name": "Levels022", "Levels": dict(sorted(legacy_levels.items()))}]
})
