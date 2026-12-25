from MachinesList import *
from PartsList import *
from Common import *
import copy

objects_array = []
block_materials = []

images = []
recipes_cutter = []
recipes_hammer = []
recipes_macerator = []
recipes_hand = []
recipes_assembler = []
recipes_furnace = []
recipes_press = []
recipes_smelt = []
recipes_gasfurn = []
recipes_disassembler = []

wire_animation = {
	"Mesh": "/Game/Blocks/Assembler/Wire/SK_WireMechanism.SK_WireMechanism",
	"Sequence": "/Game/Blocks/Assembler/Wire/A_WireProduction_Loop.A_WireProduction_Loop",
}

foil_animation = {
	"Mesh": "/Game/Blocks/Assembler/Foil/SK_FoilMechanism.SK_FoilMechanism",
	"Sequence": "/Game/Blocks/Assembler/Foil/A_FoilProduction_Loop.A_FoilProduction_Loop",
}

def append_metal_macerator_recipe(material_name, part_suffix, input_count, dust_count, material_tier):
	recipes_macerator.append({
		"Name": material_name + part_suffix,
		"Input": one_item(material_name + part_suffix, input_count),
		"ResourceInput": {
			"Name": "Kinetic",
			"Count": 15
		},
		"Output": one_item(material_name + "Dust", dust_count),
		"Ticks": 80,
		"Tier": material_tier,
	})

def generate_part(name, material_dict, tier_override=None):
	part = named_part(name)
	material = material_dict["Name"]
	tier = item_tier(material_dict)
	if tier_override is not None:
		tier = tier_override
	if "Composed" in part:
		label = ["machines_label_format", "common", [material, "common"], [part["Name"], "parts"]]
	else:
		label = [material + part["Name"], "parts"]
	item = { "Class": "StaticItem",
		"Name": material + part["Name"],
		"Label": label,
		"Image": "T_" + material + part["Name"],
		"StackSize": part["StackSize"],
		"Materials" : [
			"/Game/Materials/" + material
		],
		"Meshes": ["/Game/Models/"+name+"Crate"],
		"ConveyorStack": 1,
		"Tier": tier,
		"Category": "Parts",
	}
	if "Meshes" in part:
		item["Meshes"] = part["Meshes"]
		item["ConveyorStack"] = len(part["Meshes"])

	if "ItemLogic" in part:
		item["ItemLogic"] = part["ItemLogic"]
		
	if "Materials" in part:
		dict = copy.deepcopy(part["Materials"])
		for i in range(0, len(dict)):
			if dict[i].find("%Material%") != -1:
				dict[i] = dict[i].replace("%Material%", material)		
		item["Materials"] = dict
	
	objects_array.append(item)

	item["DescriptionParts"] = [["Part","common"]]
	
	images.append({ "NewName": "T_" + material + part["Name"],
		"Base": "T_" + part["Name"],
		"MulMask": "T_Material" + material,
		"AddMask": "T_" + part["Name"] + additive_ico,
	})

for material in materials:
	material_tier = 0 if "Tier" not in material else material["Tier"]
	m_name = material["Name"]

	if "Items" not in material:
		print("Material "+ m_name +" has no Items")
		continue

	if "SolarCell" in material["Items"] and material_tier > 1:
		cell_tier = material_tier + 1
		generate_part("SolarCell", material, cell_tier)

		if material_tier == 2:
			recipes_hand.append({
				"Name": m_name + "SolarCell",
				"Input": items([
					["Silicon", 15],
					["CopperWire", 5]
				]),
				"Output": one_item(m_name + "SolarCell"),
				"Ticks" : 80,
				"Tier": cell_tier
			})
		elif material_tier == 3:
			recipes_hand.append({
				"Name": m_name + "SolarCell",
				"Input": items([
					["SiliconWafer", 5],
					["CopperWire", 5]
				]),
				"Output": one_item(m_name + "SolarCell"),
				"Ticks" : 80,
				"Tier": cell_tier
			})
		else:
			recipes_hand.append({
				"Name": m_name + "SolarCell",
				"Input": items([
					[tier_material[material_tier]+"SolarCell", 4],
					["CopperWire", 2],
					["Processor" if material_tier > 3 else {}]
				]),
				"Output": one_item(m_name + "SolarCell"),
				"Ticks" : 80,
				"Tier": cell_tier
			})

	if "Alternator" in material["Items"] and material_tier > 0:
		machine_tier = material_tier + 1
		generate_part("Alternator", material, machine_tier)
		if material_tier == 1:
			recipes_hand.append({
				"Name": m_name + "Alternator",
				"Input": items([
					["CopperWire", 48],
					["CopperPlate", 12]
				]),
				"Output": one_item(m_name + "Alternator"),
				"Ticks" : 120,
				"Tier": machine_tier
			})
		else:
			recipes_hand.append({
				"Name": m_name + "Alternator",
				"Input": items([
					[tier_material[material_tier] + "Alternator", 2],
					["CopperWire", 12],
					["Processor", 1]
				]),
				"Output": one_item(m_name + "Alternator"),
				"Ticks" : 120,
				"Tier": machine_tier
			})
		recipes_assembler.append(dict(recipes_hand[-1], Animation=motor_animation))

	if "Foil" in material["Items"]:
		generate_part("Foil", material)
		recipes_assembler.append({
			"Name": m_name + "Foil",
			"Input": one_item(m_name + "Plate"),
			"Output": one_item(m_name + "Foil", 3),
			"Ticks" : 80,
			"Tier": material_tier,
			"Animation": foil_animation,
		})
		recipes_hand.append({
			"Name":m_name+"Foil",
			"Input": one_item(m_name+"Plate", 1),
			"Output": one_item(m_name+"Foil", 1),
			"Ticks" : 20,
			"Tier": material_tier,
		})

	if "Parts" in material["Items"]:
		generate_part("Parts", material)
		recipes_hand.append({
			"Name": m_name + "Parts",
			"Input": one_item(m_name + "Plate", 2),
			"Output": { "Items": [
				{
					"Name": m_name + "Parts",
					"Count": 1
				}
			]},
			"Ticks" : 80,
			"Tier": material_tier
		})

	if "Sheet" in material["Items"]:
		generate_part("Sheet", material)

	if "Wire" in material["Items"]:
		generate_part("Wire", material)
		recipes_assembler.append({
			"Name":m_name+"Wire2",
			"Input": one_item(m_name+"Plate", 1),
			"Output": one_item(m_name+"Wire", 2),
			"Ticks" : 40,
			"Tier": material_tier,
			"Animation": wire_animation,
			"Colors": [material["Color"]],
		})
		recipes_hand.append({
			"Name":m_name+"Wire",
			"Input": one_item(m_name+"Plate", 1),
			"Output": one_item(m_name+"Wire", 1),
			"Ticks" : 80,
			"Tier": material_tier,
		})

	if "Abstract" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": m_name,
			"Image": "T_" + m_name,
			
			"StackSize": 1,
			"Label": [m_name, "parts"],
			"Type": "Abstract"
		}


		if "Tier" in material:
			item["Tier"] = item_tier(material)
		
		if "Unit" in material:
			item["Unit"] = material["Unit"]
			
		if "UnitMul" in material:
			item["UnitMul"] = material["UnitMul"]
			
		if "Category" in material:
			item["Category"] = material["Category"]
			
		if "Description" in material:
			item["DescriptionParts"] = material["Description"]
			
		objects_array.append(item)
	
	if "Exact" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": material["Name"],
			"Image": "T_" + material["Name"],
			"StackSize": 64 if material["Name"] != "Signal" else 214748364,
			"Label": [material["Name"], "parts"],
		}

		if "Tier" in material:
			item["Tier"] = item_tier(material)

		if "CustomData" in material:
			item["CustomData"] = material["CustomData"]
				
		if "Category" in material:
			item["Category"] = material["Category"]

		item["DescriptionParts"]= []
			
		if "Description" in material:
			item["DescriptionParts"].extend(material["Description"])
			
		if "Unit" in material:
			item["Unit"] = material["Unit"]
			
		if "StackSize" in material:
			item["StackSize"] = material["StackSize"]
			
		if "Meshes" in material:
			item["Meshes"] = material["Meshes"]
			item["ConveyorStack"] = len(material["Meshes"])
			item["Materials"] =	[
				"/Game/Materials/" + material["Name"]
			]

		if "Category" in material and material["Category"] == "Parts":
			item["DescriptionParts"].extend([["Part","common"]])

		if "Circuit" in material:
			item["DescriptionParts"].extend([["Circuit", "common"], ["computation", "common", pow(10, material_tier - 1)*30*20]])

		if "Materials" in material:
			item["Materials"] = material["Materials"]

		if "Module" in material:
			item["Block"] = material["Name"]
			item["ItemLogic"] = "BuildingSingleBlockItemLogic"
			objects_array.append({
				"Class": "StaticBlock",
				"Name": material["Name"],
				"Item": material["Name"],
				"BlockLogic": "ExtensionBlockLogic",
				"ReplaceTag": "ProductivityModule",
				"Minable": {"Result": material["Name"]},
				"Tier": material["Tier"],
				"Level": 0,
				"NoActorRenderable": True,
				"CoverParts": [{"Cover": material["Name"] + "Casing", "Offset": [0, 0, -0.5]}],
				"ExtensionProductivity": material["Module"]["Productivity"],
				"ExtensionSpeed": material["Module"]["Speed"],
				"ExtensionEnergy": material["Module"]["Energy"],
			})

		if "Burnable" in material:
			recipes_furnace.append({
				"Name": material["Name"],
				"Input":{
					"Items":[
						{
							"Name": material["Name"],
							"Count": 1
						}
					]
				},
				"Output":{
					"Items":[
					],
					
				},
				"Ticks" : fuel_burn_time(material, furnace_output()),
			})
			item["DescriptionParts"].extend([["burnable", "common", fuel_value(material)]])
			item["Tags"] = fuel_tags()
			if "Efficiency" in material["Burnable"]:
				item["FuelEfficiency"] = material["Burnable"]["Efficiency"]

		objects_array.append(item)

	if "Plate" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": material["Name"] + "Plate",
			"Image": "T_" + material["Name"] + "Plate",
			"StackSize": 128,
			"Meshes": plate_meshes,
			"ConveyorStack": len(plate_meshes),
			"Materials": [
				"",
				"/Game/Materials/" + material["Name"]
			],			
			"Label": [material["Name"] + "Plate", "parts"],
			"Category": "Plate",
		}

		if "Tier" in material:
			item["Tier"] = item_tier(material)
		
		if "Category" in material:
			item["Category"] = material["Category"]
			
		objects_array.append(item)
		
		images.append({ "NewName": "T_" + material["Name"] + "Plate",
			"Base": "T_" + "Plate",
			"MulMask": "T_Material" + material["Name"],
			"AddMask": "T_" + "Plate" + additive_ico,
		})
			
		if "Dust" in material["Items"]:
			if "Smelting" in material and "Smelter" in material["Smelting"]:
				recipes_smelt.append({
					"Name": material["Name"] + "Plate",
					"Input": one_item(material["Name"] + "Dust"),
					"Output": one_item(material["Name"] + "Plate"),
					"Ticks" : 60,
				})
		
			append_metal_macerator_recipe(material["Name"], "Plate", 1, 1, material_tier)
			if "Wire" in material["Items"]:
				append_metal_macerator_recipe(material["Name"], "Wire", 2, 1, material_tier)
			if "Foil" in material["Items"]:
				append_metal_macerator_recipe(material["Name"], "Foil", 3, 1, material_tier)
			if "Parts" in material["Items"]:
				append_metal_macerator_recipe(material["Name"], "Parts", 1, 2, material_tier)
			
	if "Block" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": material["Name"] + "Block",
			"Image": "T_" + material["Name"] + "Block",
			"StackSize": 999,
			"Materials" : [
				"/Game/Materials/" + material["Name"]
			],			
			"Label": [material["Name"] + "Block", "parts"],
			"Category": "Block",
			"ItemLogic": building_cube_logic,
			"Block": material["Name"] + "Block",
		}
		
		if "Tier" in material:
			item["Tier"] = metal_block_level(material)

		if "Category" in material:
			item["Category"] = material["Category"]
			
		objects_array.append(item)
		block_materials.append(material)
		
		images.append({ "NewName": "T_" + material["Name"] + "Block",
				"Base": "T_" + "Block",
				"MulMask": "T_Material" + material["Name"],
				"AddMask": "T_" + "Block" + additive_ico,
			})
	
	if "Fluid" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": material["Name"] + "",
			"Image": "T_" + material["Name"] + "",
			
			"StackSize": 1000,
			"Category": "",
			"Label": [material["Name"], "parts"],
			
			"UnitMul": fluid_unit_mul(),

			"Category": "Fluid",
			"DescriptionParts":[["Fluid","common"],["ByPipes","common"]],
			"Type": "Fluid"
		}

		if "Tier" in material:
			item["Tier"] = item_tier(material)
		
		if "Category" in material:
			item["Category"] = material["Category"]
		
		
		if "Burnable" in material:
			item["DescriptionParts"].append(["burnable", "common", fluid_fuel_value(material)])
			item["Tags"] = fuel_tags()

		objects_array.append(item)

		
		if "UnitMul" in material:
			item["UnitMul"] = material["UnitMul"]
			
		if "Color" in material:
			item["Color"] = material["Color"]
		
		if "Burnable" in material:
			duration, count = fluid_furnace_pair(material)
			recipes_gasfurn.append({
				"Input":{
					"Items":[
						{
							"Name": material["Name"] + "",
							"Count": count
						}
					]
				},
				"Output":{
					"Items":[
					],
					
				},
				"Ticks" : duration,
				"Name": material["Name"] + "",
			})
	
	if "Gas" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": material["Name"] + "",
			"Image": "T_" + material["Name"] + "",
			
			"StackSize": 1000,
			"Category": "",
			"Label": [material["Name"], "parts"],
			
			"UnitMul": fluid_unit_mul(),

			"Category": "Fluid",
			"DescriptionParts":[["Gas","common"],["ByPipes","common"]],
			"Type": "Fluid"
		}

		if "Tier" in material:
			item["Tier"] = item_tier(material)
		
		if "Category" in material:
			item["Category"] = material["Category"]

		if "UnitMul" in material:
			item["UnitMul"] = material["UnitMul"]
			
		if "Color" in material:
			item["Color"] = material["Color"]

		if "Burnable" in material:
			item["DescriptionParts"].append(["burnable", "common", fluid_fuel_value(material)])
			item["Tags"] = fuel_tags()

		objects_array.append(item)
		
		
		if "Burnable" in material:
			duration, count = fluid_furnace_pair(material)
			recipes_gasfurn.append({
				"Input":{
					"Items":[
						{
							"Name": material["Name"] + "",
							"Count": count
						}
					]
				},
				"Output":{
					"Items":[
					],
					
				},
				"Ticks": duration,
				"Name": material["Name"],
			})
	
	if "Dust" in material["Items"]:
		item = { "Class": "StaticItem",
			"Name": material["Name"] + "Dust",
			"Image": "T_" + material["Name"] + "Dust",
			
			"StackSize": 64,
			
			"Label": [material["Name"] + "Dust", "parts"],
			"Meshes": ["/Game/Models/DustCrate"],
			"ConveyorStack": 1,
			"Materials": [
				"",
				"/Game/Materials/" + material["Name"] + "Dust"
			],
			"UnitMul": 1,
			"Category": "Dust",
		}

		if "Tier" in material:
			item["Tier"] = item_tier(material)
		
		if "Category" in material:
			item["Category"] = material["Category"]

		if "Burnable" in material:
			item["DescriptionParts"].append(["burnable", "common", fuel_value(material)])
			item["Tags"] = fuel_tags()
		
		dustItem = { "NewName": "T_" + material["Name"] + "Dust",
			"Base": "T_" + "Dust",
			"MulMask": "T_Material" + material["Name"],
			"AddMask": ["T_" + "Dust" + additive_ico],
		}
		if material["Name"] == "Platinum":
			dustItem["AddMask"].append("T_" + "Shiny" + additive_ico)
		images.append(dustItem)

		if "Burnable" in material:
			recipes_furnace.append({
				"Name": material["Name"] + "Dust",
				"Input":{
					"Items":[
						{
							"Name": material["Name"] + "Dust",
							"Count": 1
						}
					]
				},
				"Output":{
					"Items":[
					],
				},
				"Ticks" : fuel_burn_time(material, furnace_output()),
			})
			item["DescriptionParts"] = [["burnable", "common", fuel_value(material)]]
			item["Tags"] = fuel_tags()

		objects_array.append(item)

for material in block_materials:
	objects_array.append({ "Class": tesselator_cube,
		"Name": material["Name"] + "Block" + tesselator,
		"Material" : "/Game/Materials/" + material["Name"]
	})

for material in block_materials:
	objects_array.append({ "Class": "StaticBlock",
		"Name": material["Name"] + "Block" + static_block,
		"Item" : material["Name"] + "Block",
		"Tesselator": material["Name"] + "Block" + tesselator,
		"Minable": decor_minable(16),
	})
			
for tool in tools:
	item_name = tool["Name"]
	item = { "Class": "StaticItem",
		"Name": item_name,
		"Image": tool["Image"] if "Image" in tool else "T_" + item_name,
		"ItemLogic": tool["ItemLogic"],
		"StackSize": tool.get("StackSize", 1),
		"Label": [tool["Name"], "parts"],
		"Category": tool["Category"] if "Category" in tool else "Tools",
	}
	if "CommonTextKeys" in tool:
		item["CommonTextKeys"] = tool["CommonTextKeys"]
	if "CustomData" in tool:
		item["CustomData"] = tool["CustomData"]
		
	objects_array.append(item)

objects_array.append({ "Class": "ItemGroup",
	"Name": "IronDustOrPlate",
	"Label": ["IronDustOrPlate", "parts"],
	"Members": ["IronDust", "IronPlate"],
	"StackSize": 64,
})

objects_array.append({ "Class": "ItemGroup",
	"Name": "AnyCarbon",
	"Label": ["AnyCarbon", "parts"],
	"Members": ["CoalDust", "Coal", "Coke"],
	"StackSize": 64,
})
					
data = {
	"Objects": objects_array
}

write_file("Generated/Mixed/parts.json", data);

objects_array = []

objects_array.append({	
		"Class": ico_generator,
		"Name": "Parts" + ico_generator,
		"Images": images
	})
	
data = {
	"Objects": objects_array
}

write_file("Generated/Resources/parts.json", data);

objects_array = []

objects_array.append({ "Class": r_dict,
	"Name": "CuttingMachine" + r_dict,
	"Recipes": recipes_cutter
})

objects_array.append({ "Class": r_dict,
	"Name": "AutomaticHammer" + r_dict,
	"Recipes": recipes_hammer
})

objects_array.append({ "Class": r_dict,
	"Name": "Macerator" + r_dict,
	"Recipes": recipes_macerator
})

for r in recipes_hand:
	r["Locked"] = True

objects_array.append({ "Class": r_dict,
	"Name": "Hand" + r_dict,
	"Recipes": recipes_hand,
	"UsedIn": [{
		"Item": "Hand",
	}]
})

objects_array.append({ "Class": r_dict,
	"Name": "Furnace" + r_dict,
	"Recipes": recipes_furnace
})

objects_array.append({ "Class": r_dict,
	"Name": "Smelter" + r_dict,
	"Recipes": recipes_smelt
})

objects_array.append({ "Class": r_dict,
	"Name": assembler_r_dict,
	"Recipes": recipes_assembler,
})

objects_array.append({ "Class": r_dict,
	"Name": "FluidFurnace" + r_dict,
	"Recipes": recipes_gasfurn,
})

data = {
	"Objects": objects_array
}

write_file("Generated/Recipes/parts.json", data)