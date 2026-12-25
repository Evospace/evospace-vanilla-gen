from Common import *
from MachinesList import *
from PartsList import *
import copy
from functools import partial

FOUNDATION = {
	"Top": [
		{"Cover": "FoundationTop", "Offset": [0, 0, -0.5]},
	],
	"Column": [
		{"Cover": "FoundationColumn", "Offset": [0, 0, -0.5]},
	],
}

FOUNDATION_HEAVY = {
	"Top": [
		{"Cover": "FoundationHeavyTop", "Offset": [0, 0, -0.5]},
	],
	"Column": [
		{"Cover": "FoundationHeavyColumn", "Offset": [0, 0, -0.5]},
	],
}

FOUNDATION_RAIL = {
	"Top": [
		{"Cover": "FoundationRailTop", "Offset": [0, 0, -0.5]},
	],
	"Column": [
		{"Cover": "FoundationColumn", "Offset": [0, 0, -0.5]},
	],
}

FOUNDATION_PIPE = {
	"Every": 3,
	"Ceiling": True,
	"Holder": [
		{"Cover": "FoundationPipeHolder", "Offset": [0, 0, -0.5]},
	],
	"Top": [
		{"Cover": "FoundationPipePost", "Offset": [0, 0, -0.5]},
	],
	"Column": [
		{"Cover": "FoundationPipePost", "Offset": [0, 0, -0.5]},
	],
}

FOUNDATION_LOGICS = ("AutoCrafter", "SelectCrafter", "SingleRecipeCrafter", "DumpCrafterBlockLogic")
EXTENDABLE_LOGICS = ("AutoCrafter", "SelectCrafter", "SingleRecipeCrafter", "AssemblerBlockLogic", "ResearchLaboratoryBlockLogic")
CRAFTER_MAX_EXTENSIONS = 1
MODULE_CRAFTER_MAX_EXTENSIONS = 4
FOUNDATION_MACHINES = {
	"Assembler": FOUNDATION,
	"DrillingRig": FOUNDATION_HEAVY,
	"FusionReactor": FOUNDATION_HEAVY,
	"FissionReactor": FOUNDATION_HEAVY,
	"FractionatingColumn": FOUNDATION_HEAVY,
	"IndustrialSteamTurbine": FOUNDATION_HEAVY,
	"IndustrialBoiler": FOUNDATION_HEAVY,
	"IndustrialGenerator": FOUNDATION_HEAVY,
	"BlastFurnace": FOUNDATION_HEAVY,
	"TeslaTower": FOUNDATION_HEAVY,
	"Pumpjack": FOUNDATION_HEAVY,
	"DroneStation": FOUNDATION,
	"SolarPanel": FOUNDATION,
	"SmallSolarPanel": FOUNDATION,
	"WindTurbine": FOUNDATION_HEAVY,
	"RailStation": FOUNDATION,
	"ItemRack": FOUNDATION,
	"Chest": FOUNDATION,
	"DeepStorage": FOUNDATION,
	"Container": FOUNDATION,
	"BatteryBox": FOUNDATION,
	"KineticAccumulator": FOUNDATION,
	"Computer": FOUNDATION,
	"Spawner": FOUNDATION,
	"SteelRail": FOUNDATION_RAIL,
	"Pipe": FOUNDATION_PIPE,
	"Shaft": FOUNDATION_PIPE,
	"CopperConnector": FOUNDATION_PIPE,
	"PowerPole": FOUNDATION,
	"PowerTower": FOUNDATION_HEAVY,
	"PowerPylon": FOUNDATION_HEAVY,
	"LogicWire": FOUNDATION_PIPE,
}

def scale_energy_per_tick(base, level, scaling="exponential"):
	if base <= 0:
		return 0
	if scaling == "linear":
		return base * (level + 1)
	if isinstance(scaling, float):
		return round(base * (1 + scaling * level))
	return (2 ** level) * base

def energy_watts(per_tick_base, level, scaling="exponential"):
	return scale_energy_per_tick(per_tick_base, level, scaling) * 20

images = []
objects_array = []
recipes_hand = []

def plate_frame_component(tier, count):
	if tier == 0:
		return {"Name": "BuildingMaterial", "Count": count}
	else:
		return {"Name": tier_material[tier] + "Plate", "Count": count}

machine_items = []
machine_blocks = []
machine_dicts = []

for machine in machines:
	for tier in range(machine["StartTier"], machine["EndTier"] + 1):
		level = tier - machine["StartTier"]

		def tiered(name):
			return tier_material[tier] + name
		
		def circuit():
			return circuits[tier]
		
		def pipe():
			return tier_material[tier] + "Pipe"
		
		def part_low():
			low_tier = tier - 1
			if low_tier > 2:
				return "SteelParts"
			return tier_material[max(low_tier, 1)] + "Parts"
		
		def part():
			return tier_material[tier] + "Parts"
		
		def plate():
			return tier_material[tier] + "Plate"
	
		
		def coil_pair(mul = 1):
			if tier <= 2:
				return ["CopperWire", 8]

			start_tier = machine["StartTier"]
			global_level = tier - start_tier
			first_coil_level = max(0, 3 - start_tier)
			coil_level = global_level - first_coil_level

			if coil_level <= 0:
				return ["CopperWire", mul*16]
			elif coil_level == 1:
				return ["BasicCoil", mul]
			elif coil_level == 2:
				return ["AdvancedCoil", mul]
			elif coil_level == 3:
				return ["PowerCoil", mul]
			
			return ["PowerCoil", mul*2]
		
		def frame_pair(mul = 1):
			if tier <= 2:
				return [tier_material[tier] + "Parts", 2 ** tier * mul]

			start_tier = machine["StartTier"]
			global_level = tier - start_tier
			first_frame_level = max(0, 3 - start_tier)
			frame_level = global_level - first_frame_level

			if frame_level <= 0:
				return ["BasicFrame", mul]
			elif frame_level == 1:
				return ["ReinforcedFrame", mul]
			elif frame_level == 2:
				return ["ReinforcedFrame", mul*2]
			elif frame_level == 3:
				return ["ModularFrame", mul]
			
			return ["ModularFrame", mul*2]
				
		def engine():
			if tier > 1:
				return tier_material[tier] + "ElectricEngine"
			return "CopperParts"
		
		def robotarm():
			return tier_material[tier] + "RobotArm"
		
		def append_recipe(recipe):
			recipe["Tier"] = tier
			recipes_hand.append(recipe)

		def wire():
			return a_wires[tier][0]
			
		def wire_count(count):
			return [a_wires[tier][0], count * a_wires[tier][1]]

		def parts_count(count):
			return {"Name": tier_material[tier] + "Parts", "Count": count}
		
		def isolators_count(count):
			return {"Name": "BuildingMaterial", "Count": count}
		
		def plates_count(count):
			return plate_frame_component(tier, count)

		block_name = machine["Name"] if "ExactName" in machine else (tier_material[tier] + machine["Name"])

		image = machine["Image"] if "Image" in machine else machine["Name"]
		tier_image = ("T_" + block_name) if "Tint" in machine else ("T_" + tier_material[tier] + image)

		label_section = machine.get("LabelSection", "machines")
		labelParts = ["machines_label_format", "common", [tier_material[tier], "common"], [machine.get("LabelName", machine["Name"]), label_section]]
		if "ExactName" in machine:
			labelParts = [machine["Name"], label_section]
		if "Label" in machine:
			labelParts = machine["Label"]

		item = { "Class": "StaticItem",
			"Name": block_name,
			"Image": ("T_" + image) if "ExactName" in machine and "TieredImage" not in machine else tier_image,
			"StackSize": machine.get("StackSize", 32),
			"Label": labelParts,
			"DescriptionParts": [] if "NoDescriptionText" in machine else [[machine.get("DescriptionName", machine["Name"]), "description"]],
			"ItemLogic": building_single_logic if "ItemLogic" not in machine else machine["ItemLogic"],
			"Tier": tier,
			"Category": machine["Category"],
		}

		arm_speed_d = [300/2,450/2,600/2,900/2,1200/2,1800/2,3600/2]

		if "Description" in machine:
			for ss in machine["Description"]:
				if ss in ("PowerInput", "PowerOutput"):
					continue
				if ss == "SpeedBonus":
					if level != 0:
						speed = 1 + machine["SpeedStep"] * level if "SpeedStep" in machine else 2**level
						item["DescriptionParts"].append(["speedbonus", "common", round(speed * 10) / 10])
				else:
					item["DescriptionParts"].append([ss, "common"])	

		if machine["Name"] == "RobotArm":
			item["DescriptionParts"].append(["dps", "common", arm_speed_d[level]])		
			
		if machine["Name"] == "ItemRack":
			item["DescriptionParts"].append(["item_rack", "common", 2048*(level+1)])

		if machine["Name"] == "DroneStation":
			item["DescriptionParts"].append(["construction_drones", "common", 4 * (level + 1)])
			item["DescriptionParts"].append(["drone_zone", "common", 2 * 48 + 2])

		if machine["Name"] == "DeepStorage":
			item["DescriptionParts"].append(["item_rack", "common", 8192 * 2 * 4**level])

		if machine["Name"] == "Computer":
			item["DescriptionParts"].append(["computations", "common", 2**level])
			computer_consumption = scale_energy_per_tick(machine["Energy"]["consumption"], level)
			computer_drain = max(1, computer_consumption // 8)
			item["DescriptionParts"].append(["electric_drain", "common", computer_drain * 20])
			
		if machine["Name"] == "FissionReactor":
			item["DescriptionParts"].append(["heat_drain", "common", 80*20])
			
		if machine["Name"] == "HeatPipe":
			item["DescriptionParts"].append(["heat_drain", "common", 20])
			
		if machine["Name"] == "Shaft":
			item["DescriptionParts"].insert(0, ["Flywheel", "description"])

		if machine["Name"] == "KineticAccumulator":
			item["DescriptionParts"].append(["battery", "common", 256000 * 2**level])
			item["DescriptionParts"].append(["kinetic_drain", "common", 80])
			
		if machine["Name"] == "Chest":
			item["DescriptionParts"].append(["chest", "common", 20+5*level])
			
		if machine["Name"] == "Container":
			item["DescriptionParts"].append(["container", "common", 30*(level+1)])
			
		if machine["Name"] == "SmallBattery":
			item["DescriptionParts"].append(["battery", "common", machine["CustomData"]["BaseCapacity"] + machine["CustomData"]["BonusCapacity"] * level])

		if "NoBlock" not in machine:
			item["Block"] = block_name

		machine_items.append(item)

		ico = {
			"NewName": tier_image,
			"Base": "T_" + image,
			"AddMask": "T_" + image + additive_ico,
		}
		if "Tint" in machine:
			ico["MulColor"] = machine["Tint"]
		else:
			ico["MulMask"] = "T_Material" + named_material(tier_material[tier])["Name"]
		images.append(ico)

		block = {
			"Name": block_name,
			"Item": block_name,
			"Class": "StaticBlock",
			"BlockLogic": machine["Name"] + "BlockLogic",
			"ReplaceTag": machine["Name"] if "ReplaceTag" not in machine else machine["ReplaceTag"],
			"Minable": {"Result": block_name},
			"Tier": tier,
			"Level": tier - machine["StartTier"]
		}

		if "Tint" in machine:
			block["Tint"] = machine["Tint"]

		energy_cfg = machine.get("Energy")
		if energy_cfg:
			scaling = energy_cfg.get("scaling", "exponential")
			if "consumption" in energy_cfg:
				block["EnergyConsumptionPerTick"] = scale_energy_per_tick(
					energy_cfg["consumption"], level, scaling)
				block["EnergyConsumptionItem"] = energy_cfg["consumption_item"]
			if "production" in energy_cfg:
				block["EnergyProductionPerTick"] = scale_energy_per_tick(
					energy_cfg["production"], level, scaling)
				block["EnergyProductionItem"] = energy_cfg["production_item"]

		if "PathFinding" in machine:
			block["BuildingMode"]  = "PathFinding"

		if "NoActorRenderable" in machine:
			block["NoActorRenderable"] = True

		if "BlockLogic" in machine:
			block["BlockLogic"] = machine["BlockLogic"]

		if "CoverParts" in machine:
			block["CoverParts"] = [
				part if "ExactName" in machine else dict(part, Cover=tier_material[tier] + part["Cover"]) for part in machine["CoverParts"]
			]

		if machine["Name"] in FOUNDATION_MACHINES:
			block["Foundation"] = FOUNDATION_MACHINES[machine["Name"]]
		elif machine.get("BlockLogic") in FOUNDATION_LOGICS:
			block["Foundation"] = FOUNDATION

		if "NoActorRenderable" not in machine:
			block["Actor"] = machine.get("Actor", block_actor(machine["Name"]))

		if "Selector" in machine:
			block["Selector"] = machine["Selector"]

		if "DefaultRotation" in machine:
			block["DefaultRotation"] = machine["DefaultRotation"]

		if "RotationLocks" in machine:
			block["RotationLocks"] = machine["RotationLocks"]
			
		if "Positions" in machine:
			block["Positions"] = machine["Positions"]

		if "MaxExtensions" in machine:
			block["MaxExtensions"] = machine["MaxExtensions"]
		elif block["BlockLogic"] in EXTENDABLE_LOGICS:
			block["MaxExtensions"] = MODULE_CRAFTER_MAX_EXTENSIONS if "MaxModules" in machine else CRAFTER_MAX_EXTENSIONS

		if "MaxModules" in machine:
			block["MaxModules"] = machine["MaxModules"]

		if "LogicExports" in machine:
			block["ExportOptions"] = machine["LogicExports"]
		if "LogicImports" in machine:
			block["ImportOptions"] = machine["LogicImports"]

		if "NoBlock" not in machine:
			machine_blocks.append(block)

		if "NoRecipes" not in machine:
			machine_dicts.append({
				"Class": r_dict,
				"Name": machine["Name"] + r_dict,
				"StartTier": machine["StartTier"],
				"UsedIn": [{
					"Item": block_name,
					"Tier": tier
				}]
			})

		if machine["Name"] == "Sign":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Plate" if tier != 0 else "BuildingMaterial",
							"Count": 1
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "AdvancedSign":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Sign",
							"Count": 1
						},
						{
							"Name": circuits[min(tier, 4)],
							"Count": 1
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "LogicWire":
			append_recipe({
				"Name": block_name,
				"Input": one_item(wire(), 2),
				"Output": one_item("LogicWire"),
				"Ticks" : 20
			})

		if machine["Name"] == "Button":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 1],
					["LogicWire", 1]
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "ToggleButton":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 1],
					[part(), 1],
					["LogicWire", 1]
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "PressurePlate":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 2],
					["LogicWire", 1]
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})
			
		if machine["Name"] == "LogicInterface":
			append_recipe({
				"Name": block_name,
				"Input":{
					"Items":[
						{
							"Name": "LogicSensor",
							"Count": 2
						},
						{
							"Name": circuits[tier],
							"Count": 1
						}
					]
				},
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "LogicDisplay" or machine["Name"] == "LogicController" or machine["Name"] == "LogicSensor" or machine["Name"] == "LogicTransceiver" or machine["Name"] == "Speaker":
			append_recipe({
				"Name": block_name,
				"Input":{
					"Items":[
						plates_count(2),
						{
							"Name": circuits[tier],
							"Count": 1
						},
						{
							"Name": "LogicWire",
							"Count": 1
						}
					]
				},
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "Container":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(3)
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "IndustrialSmelter":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					wire_count(32),
					[plate(), 12],
					frame_pair(3),
					["BuildingMaterial", 64]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 80
			})
			
		if machine["Name"] == "PyrolysisUnit":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 6],
					["CopperPipe", 5 + parts_ramp(level, 5)],
					frame_pair(2)
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})	
			
		if machine["Name"] == "Electrolyzer":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 3],
					["CoalDust", 2],
					[cables[tier], 2 + parts_ramp(level)]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Fermenter":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 2],
					[part(), 6 + parts_ramp(level)]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "IndustrialChemReactor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 15],
					["Glass", 10],
					frame_pair(2),
					[engine(), 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 40
			})

		if machine["Name"] == "AtmosphericCondenser":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 5],
					[part(), 2],
					frame_pair(1),
					["CopperPipe", 5 + parts_ramp(level)]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "ChemicalBath":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 8],
					[part(), 10],
					frame_pair(2),
					[engine(), 1]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 40
			})

		if machine["Name"] == "CopperLamp":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 2],
					["Triod"],
					["CopperWire", 2]
				]),
				"Output": one_item(block_name),
				"Ticks" : 40
			})

		if machine["Name"] == "CopperWallLamp":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 2],
					["Triod"],
					["CopperWire", 2]
				]),
				"Output": one_item(block_name),
				"Ticks" : 40
			})

		if machine["Name"] in ("SteelWallLamp", "StainlessSteelWallLamp"):
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 2],
					["Glass"],
					wire_count(2)
				]),
				"Output": one_item(block_name),
				"Ticks" : 40
			})

		if machine["Name"] == "Extension":
			append_recipe({
				"Name": block_name,
				"Input": {
					"Items": [
						{"Name": plate(), "Count": 4},
						parts_count(2)
					]
				},
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "Lamp":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 2],
					["Glass"],
					wire_count(2)
				]),
				"Output": one_item(block_name),
				"Ticks" : 40
			})

		if machine["Name"] == "Radio":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 6],
					wire_count(8),
					["Triod", 2],
					["Circuit", 2],
				]),
				"Output": one_item(block_name),
				"Ticks" : 40
			})

		if machine["Name"] == "Sifter":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(4),
						parts_count(4 + parts_ramp(level)),
						{
							"Name": tier_material[tier] + "ElectricEngine",
							"Count": 1
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 40
			})
			
		if machine["Name"] == "Mixer":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 4],
					[part(), 5],
					frame_pair(2),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "ElectricalSwitch":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 4],
					[part(), 1 + parts_ramp(level)],
					[cables[tier]]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Tank":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": one_item(plate(), 12),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Monitor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 3],
					["Glass", 4],
					[cables[tier], 1]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "BigMonitor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 6],
					["Glass", 8],
					[cables[tier], 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "HugeMonitor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 9],
					["Glass", 12],
					[cables[tier], 3]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "SolarPanel" or machine["Name"] == "SmallSolarPanel":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 4],
					frame_pair(1 if machine["Name"] == "SmallSolarPanel" else 3),
					[tier_material[tier] + "SolarCell", 1 if machine["Name"] == "SmallSolarPanel" else 10]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "WindTurbine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 8],
					frame_pair(4),
					[tiered("Alternator"), 1],
					[cables[tier], 4]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "StirlingEngine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[part_low(), 2 + parts_ramp(level, 2)],
					[plate(), 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "SteamEngine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[part_low(), 2 + parts_ramp(level, 2)],
					[tier_material[tier] + "Pipe", 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Generator" or machine["Name"] == "IndustrialGenerator":
			count_mul = 1 if machine["Name"] == "Generator" else 3
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 8 * count_mul],
					wire_count(12 * count_mul),
					frame_pair(count_mul),
					[circuit(), 1 * count_mul]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "CompactGenerator":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 1],
					wire_count(2),
					frame_pair(),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "AutomaticHammer":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 4],
					[part(), 1 + parts_ramp(level)],
					frame_pair(),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Macerator":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 2],
					frame_pair(),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Chest":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Plate" if tier != 0 else "BuildingMaterial",
							"Count": 5
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Boiler":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(3),
						parts_count(1 + parts_ramp(level))
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "IndustrialBoiler":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Pipe",
							"Count": 25
						},
						plates_count(30),
						parts_count(10 + level*5),
						{
							"Name": circuits[tier],
							"Count": 1
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 100
			})
			
		if machine["Name"] == "Oven":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["BuildingMaterial", 10],
					[tiered("Pipe"), 10]
				], level),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "BlastFurnace":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["BuildingMaterial", 20],
					[tiered("Pipe"), 20]
				], level),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "ElectricFurnace":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 3],
					[wire(), 6 + level*3],
					["BuildingMaterial", 6]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Smelter":
			recipe = {
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(4)
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			}
			if tier > 0:
				recipe["Input"]["Items"].append({
						"Name": "StoneSmelter",
						"Count": 1
					})
			append_recipe(recipe)
			
		if machine["Name"] == "Furnace":
			recipe = {
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Plate"+ static_item if tier > 0 else "BuildingMaterial",
							"Count": 4
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			}
			if tier > 0:
				recipe["Input"]["Items"].append({
						"Name": "StoneFurnace",
						"Count": 1
					})
			append_recipe(recipe)

		if machine["Name"] == "DrillingRig":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 4],
					[robotarm(), 1 + level],
					frame_pair(3),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine.get("BlockLogic") == "ResearchLaboratoryBlockLogic":
			append_recipe({
				"Name": block_name,
				"Input": items([
					[plate(), 4],
					frame_pair(3),
					[tier_material[min(tier, 6)] + "Computer", 4],
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "FractionatingColumn":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 10+level],
					["StainlessSteelPipe", 10 + parts_ramp(level)],
					frame_pair(2),
					[tier_material[tier] + "Pump", 6]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 40
			})

		if machine["Name"] == "FluidFurnace":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[tier_material[tier] + "Furnace"],
					[pipe(), 2 + parts_ramp(level)]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Separator":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[pipe(), 2],
					frame_pair()
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Assembler":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[robotarm(), 4],
					[plate(), 3],
					frame_pair(2),
					[circuit(), 4]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Pumpjack":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 5],
					[part(), (2 + parts_ramp(level, 2))*4],
					[pipe(), 5],
					[circuit(), 3]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Shaft":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(1),
						parts_count(4 + parts_ramp(level))
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "KineticAccumulator":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 8],
					[part(), 8 + parts_ramp(level) * 2],
					[tier_material[2] + "Shaft", 2],
					frame_pair(2),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 40
			})
			
		if machine["Name"] == "Constructor":
			machine_dicts.append({ 
				"Class": r_dict,
				"Name": "Hand" + r_dict,
				"UsedIn": [{
					"Item": tier_material[tier] + machine["Name"],
					"Tier": tier
				}]
			})
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[robotarm(), 1],
					[plate(), 3],
					frame_pair(1),
					[circuit(), 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "FissionReactor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["CopperHeatPipe", 25],
					[plate(), 100],
					[part(), 100],
					[circuit(), 10 + 3 * level],
					["BuildingMaterial", 128]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "FusionReactor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["CopperHeatPipe", 25],
					[plate(), 40],
					[wire(), 100],
					[circuit(), 15 + 5 * level],
					["PlatinumReflector", 40],
					["BuildingMaterial", 128]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 300
			})
			
		if machine["Name"] == "SteelRail":
			append_recipe({
				"Name": block_name,
				"Input": items([
					["SteelPlate", 2],
					["SteelParts", 4],
					["BuildingMaterial", 8]
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "RailStation":
			append_recipe({
				"Name": block_name,
				"Input": items([
					["SteelPlate", 8],
					["SteelParts", 8],
					["BuildingMaterial", 16]
				]),
				"Output": one_item(block_name),
				"Ticks" : 100
			})

		if machine["Name"] == "RailSignal" or machine["Name"] == "RailChainSignal":
			append_recipe({
				"Name": block_name,
				"Input": items([
					["SteelPlate", 1],
					["SteelParts", 2],
					["Circuit", 1 if machine["Name"] == "RailSignal" else 2],
					["CopperWire", 4]
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "Riteg":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["PlutoniumCell"],
					frame_pair(2),
					[plate(), 8],
					["CopperPipe", 20 + 5 * level]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 100
		})
			
		if machine["Name"] == "RobotArm":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 1],
					[part_low(), 2**(level+1)]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Loader":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[robotarm(), 5],
					[engine(), 1],
					[circuit(), 2],
					frame_pair()
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "HeatPipe":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": one_item(plate(), 4),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 10
			})
			
		if machine["Name"] == "Pump":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[robotarm()],
					[pipe()]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "WaterWell":
			append_recipe({
				"Name": block_name,
				"Input": items([
					["CopperPump", 1],
					[pipe(), 4]
				]),
				"Output": one_item(block_name),
				"Ticks" : 20
			})

		if machine["Name"] == "OreWasher":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 7],
					[pipe(), 2],
					frame_pair(2)
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Pipe":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": one_item(plate()),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 5
			})

		if machine["Name"] == "Vent":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[pipe()],
					[part(), 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Spawner":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 10]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Computer":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(1),
						{
							"Name": circuits[tier],
							"Count": 4
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Conveyor":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate()],
					[part(), 1 + parts_ramp(level, 1)]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Splitter":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Conveyor",
							"Count": 2,
						},
						{
							"Name": tier_material[tier] + "Parts",
							"Count": 8
						},
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Sorter":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": tier_material[tier] + "Splitter",
							"Count": 1,
						},
						{
							"Name": circuits[tier],
							"Count": 3,
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "Destroyer":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(10),
						{
							"Name": tier_material[tier] + "Parts",
							"Count": 8
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "ArcSmelter":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["BuildingMaterial", 32],
					[part(), 4],
					wire_count(5)
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "CopperConnector":
			append_recipe({
				"Name": machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": "CopperWire",
							"Count": 1
						}
					]
				},
				"Output": one_item(machine["Name"]),
				"Ticks" : 5
			})

		if machine["Name"] == "PowerPole":
			append_recipe({
				"Name": machine["Name"],
				"Input": items([
					["BuildingMaterial", 8],
					[part(), 2],
					wire_count(4)
				]),
				"Output": one_item(machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "PowerTower":
			append_recipe({
				"Name": machine["Name"],
				"Input": items([
					["BuildingMaterial", 32],
					[part_low(), 16],
					[plate(), 8],
					wire_count(8)
				]),
				"Output": one_item(machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "PowerPylon":
			append_recipe({
				"Name": machine["Name"],
				"Input": items([
					["BuildingMaterial", 64],
					[part(), 32],
					[plate(), 16],
					["AdvancedCoil", 16],
					wire_count(32)
				]),
				"Output": one_item(machine["Name"]),
				"Ticks" : 40
			})

		if machine["Name"] == "ElectricEngine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					frame_pair(),
					[plate(), 2],
					coil_pair(),
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "CombustionEngine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 10],
					[part(), 3*8],
					[circuit(), 1],
					["Catalyst"]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 100
			})
			
		if machine["Name"] == "BatteryBox":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": cables[tier],
							"Count": 2 * (level + 1)
						},
						{
							"Name": "Battery",
							"Count": 10 + level * 3
						},
						plates_count(2),
						{
							"Name": circuits[tier],
							"Count": 1
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "SmallBattery":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": cables[tier],
							"Count": 2
						},
						plates_count(2),
						{
							"Name": "AluminiumParts",
							"Count": 5 * level + 10
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "Diode":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": cables[tier],
							"Count": 2
						},
						{
							"Name": "Silicon",
							"Count": parts_ramp(level, 3),
						},
						plates_count(1)
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "SteamTurbine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(8),
						{
							"Name": tier_material[tier] + "Parts",
							"Count": 2*8
						},
						{
							"Name": tier_material[tier] + "Pipe",
							"Count": 4
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "IndustrialSteamTurbine":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(50),
						{
							"Name": tier_material[tier] + "Parts",
							"Count": 4*8
						},
						{
							"Name": tier_material[tier] + "Pipe",
							"Count": 10
						},
						{
							"Name": circuits[tier],
							"Count": 2
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})
			
		if machine["Name"] == "HeatExchanger":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(3),
						{
							"Name": "CopperPipe",
							"Count": 10
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "KineticHeater":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						plates_count(3),
						{
							"Name": "CopperPipe",
							"Count": 4 + parts_ramp(level, 4)
						}
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "AutomaticFarm":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["DirtSurface", 4],
					[tier_material[tier] + "RobotArm", 4],
					frame_pair(3),
					[circuit(), 6]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "ItemRack":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input":{
					"Items":[
						{
							"Name": "Log",
							"Count": 8
						},
						parts_count(8)
					]
				},
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 20
			})

		if machine["Name"] == "DeepStorage":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					["StorageCore", 1+level],
					[plate(), 8],
					frame_pair(2),
					[circuit(), 2]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 60
			})

		if machine["Name"] == "DroneStation":
			append_recipe({
				"Name": tier_material[tier] + machine["Name"],
				"Input": items([
					[plate(), 8],
					frame_pair(2),
					["Drone", 4 * (level + 1)],
					[circuit(), 4]
				]),
				"Output": one_item(tier_material[tier] + machine["Name"]),
				"Ticks" : 60
			})

		# Validation moved to ValidateTiers

objects_array.extend(machine_items)
objects_array.extend(machine_blocks)
objects_array.extend(machine_dicts)

data = {
	"Objects": objects_array
}

write_file("Generated/Mixed/machines.json", data)

objects_array = []

objects_array.append({	
	"Class": ico_generator,
	"Name": "AllMachines" + ico_generator,
	"Images": images
})
	
data = {
	"Objects": objects_array
}

write_file("Generated/Resources/machines.json", data)

objects_array = []

objects_array.append({ "Class": r_dict,
	"Name": "Hand" + r_dict,
	"StartTier": HAND_START_TIER,
	"Recipes": recipes_hand
})

data = {
	"Objects": objects_array
}

write_file("Generated/Recipes/machines.json", data)