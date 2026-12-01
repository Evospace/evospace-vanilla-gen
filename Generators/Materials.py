from Common import *

material_array_metal1 = [
	"/Game/Materials/Stone",
	"/Game/Materials/Copper",
	"/Game/Materials/Steel",
	"/Game/Materials/Aluminium",
	"/Game/Materials/StainlessSteel",
	"/Game/Materials/Titanium",
	"/Game/Materials/Composite",
	"/Game/Materials/Neutronium"
]

tier_material = [
	"Stone",
	"Copper",
	"Steel",
	"Aluminium",
	"StainlessSteel",
	"Titanium",
	"Composite",
	"Neutronium",
	"Neutronium"
]

def extract_tier(something):
	if isinstance(something, int):
		return something
	
	if isinstance(something, dict):	
		if "Tier" in something:
			return something["Tier"]
			
	if isinstance(something, str):
		for i in range(0,7):
			if something.find(tier_material[i]) != -1:
				return i
			
	raise Exception(f"{something} is not a dict with Tier or not a tier string")

def named_material(name):
	list = [x for x in materials if x["Name"] == name]
	if len(list) > 0:
		return list[0]
	
	raise Exception(f"{name} is not a material")

def metal_block_level(material):
	return material["Tier"] + 1 if "Tier" in material else material["BlockLevel"]

def item_tier(material):
	return material["ItemTier"] if "ItemTier" in material else material.get("Tier", 0)

tiered_parts_list_no_dust = ["Plate", "Block", "Parts", "SolarCell", "Alternator"]
tiered_parts_list = tiered_parts_list_no_dust + ["Dust"]

materials = [
	{
		"Name": "Hand",
		"Category": "Resource",
		"Label": "Hand",
		"Items": ["Exact"],
	},{
		"Name": "NoMaterial",
		"Label": "NoMaterial",
	},{
		"Name":"Computations",
		"Category": "Resource",
		"Label":"Computations",
		"Items": ["Abstract"],
		"Description" : [["calculations", "common"]],
	},{
		"Name": "Heat",
		"Category": "Resource",
		"Label": "Heat",
		"Items": ["Abstract"],
		"Unit": "J",
		"UnitS": "W",
		"UnitMul" : 1,
	},{
		"Name": "Electricity",
		"Category": "Resource",
		"Label": "Electricity",
		"Items": ["Abstract"],
		"Unit": "J",
		"UnitS": "W",
		"UnitMul" : 1,
	},{
		"Name": "Kinetic",
		"Category": "Resource",
		"Label": "Kinetic",
		"Items": ["Abstract"],
		"Unit": "J",
		"UnitS": "W",
		"UnitMul" : 1,
	},{
		"Name": "BasicCoil",
		"Label": "Basic Coil",
		"Items": ["Exact"],
		"Category": "Parts",
		"Tier": 2,
	},{
		"Name": "AdvancedCoil",
		"ItemTier": 4,
		"Label": "Advanced Coil",
		"Items": ["Exact"],
		"Category": "Parts",
		"Tier": 3,
	},{
		"Name": "PowerCoil",
		"ItemTier": 5,
		"Label": "Power Coil",
		"Items": ["Exact"],
		"Category": "Parts",
		"Tier": 4,
	},{
		"Name": "BasicFrame",
		"Label": "Basic Frame",
		"Items": ["Exact"],
		"Tier": 2,
		"Meshes": ["/Game/Models/FrameCrate"],
		"Materials": ["", ""],
		"Category": "Parts",
	},{
		"Name": "ReinforcedFrame",
		"Label": "Reinforced Frame",
		"Items": ["Exact"],
		"Tier": 3,
		"Meshes": ["/Game/Models/FrameCrate"],
		"Materials": ["", "/Game/Materials/BlackSteel"],
		"Category": "Parts",
	},{
		"Name": "ModularFrame",
		"Label": "Modular Frame",
		"Items": ["Exact"],
		"Tier": 4,
		"Meshes": ["/Game/Models/FrameCrate"],
		"Materials": ["", "/Game/Materials/StainlessSteel"],
		"Category": "Parts",
	},{
		"Name": "Copper",
		"ItemTier": 1,
		"Label": "Copper",
		"Items": tiered_parts_list + ["Wire"],
		"Smelting": ["Smelter", "ArcFurnace"],
		"Tier": 0,
		"Color": [0.95, 0.63, 0.53],
	},{
		"Name": "Gold",
		"Label": "Gold",
		"Items": ["Plate", "Dust", "Block", "Wire"],
		"Smelting": ["Smelter", "ArcFurnace"],
		"Tier": 2,
		"Color": [1.0, 0.765, 0.337],
	},{
		"Name": "Platinum",
		"Label": "Platinum",
		"Items": ["Plate", "Dust", "Block", "Wire", "Foil"],
		"Smelting": ["ArcFurnace"],
		"Tier": 5,
		"Color": [0.926, 0.952, 1.0],
	},{
		"Name": "PlatinumReflector",
		"Category": "Parts",
		"Label": "Platinum Reflector",
		"Items": ["Exact"],
		"Tier": 6,
	},{
		"Name": "PlatinumSolution",
		"Label": "Platinum Solution",
		"Items": ["Fluid"],
		"Tier": 5,
	},{
		"Name": "AmmoniumChloride",
		"Category": "Chemical",
		"Label": "Ammonium Chloride",
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/DustCrate"],
		"Materials": ["", "/Game/Materials/AmmoniumChloride"],
		"Tier": 5,
	},{
		"Name": "Iron",
		"Label": "Iron",
		"Items": ["Plate", "Dust", "Block"],
		"Smelting": ["Smelter", "ArcFurnace"],
		"Tier": 2,
	},{
		"Name": "CircuitBoard",
		"Label": "Circuit Board",
		"Items": ["Exact"],
		"Meshes":["/Game/Models/BoardCrate"],
		"Materials":["/Game/Materials/Plastic"],
		"Tier": 1,
		"Category": "Parts",
	},{
		"Name": "Triod",
		"Label": "Triod",
		"Items": ["Exact"],
		"Meshes":["/Game/Models/TriodeCrate"],
		"Tier": 1,
		"Category": "Parts",
	},{
		"Name": "Resistor",
		"ItemTier": 3,
		"Label": "Resistor",
		"Items": ["Exact"],
		"Meshes":["/Game/Models/ResistorCrate"],
		"Materials":[],
		"Tier": 1,
		"Category": "Parts",
	},{
		"Name": "Transistor",
		"ItemTier": 3,
		"Label": "Transistor",
		"Items": ["Exact"],
		"Meshes":["/Game/Models/TransistorCrate"],
		"Tier": 1,
		"Category": "Parts",
	},{
		"Name": "Steel",
		"ItemTier": 2,
		"Label": "Steel",
		"Smelting": ["ArcFurnace"],
		"Items": tiered_parts_list,
		"Tier": 1,
	},{
		"Name": "Aluminium",
		"ItemTier": 3,
		"Label": "Aluminium",
		"Items": tiered_parts_list + ["Foil"],
		"Smelting": ["ArcFurnace"],
		"Tier": 2,
	},{
		"Name": "AluminiumOxide",
		"Label": "Aluminium Oxide",
		"Items": ["Dust", "Block"],
		"BlockLevel": 3,
	},{
		"Name": "StainlessSteel",
		"ItemTier": 4,
		"Label": "Stainless Steel",
		"Smelting": ["ArcFurnace"],
		"Items": tiered_parts_list,
		"Tier": 3,
	},{
		"Name": "Titanium",
		"ItemTier": 5,
		"Label": "Titanium",
		"Smelting": ["InductionFurnace"],
		"Items": tiered_parts_list,
		"Tier": 4,
	},{
		"Name": "TitaniumTetrachloride",
		"ItemTier": 5,
		"Label": "Titanium Tetrachloride",
		"Items": ["Fluid"],
		"Tier": 4,
	},{
		"Name": "TitaniumSponge",
		"ItemTier": 5,
		"Category": "Chemical",
		"Label": "Titanium Sponge",
		"Smelting": [],
		"Items": ["Exact"],		
		"Meshes":["/Game/Models/SpongeCrate"],
        "Materials":["", "/Game/Materials/TitaniumOreGravel"],
		"Tier": 4,
	},{
		"Name": "TitaniumOxide",
		"Label": "Titanium Oxide",
		"Items": ["Dust"],
		"Tier": 4,
	},{
		"Name": "PreparedTitaniumOxide",
		"ItemTier": 5,
		"Label": "Prepared Titanium Oxide",
		"Items": ["Dust"],
		"Tier": 4,
	},{
		"Name": "HotNeutroniumPlate",
		"ItemTier": 7,
		"Category": "Plate",
		"Label": "Hot Neutronium Plate",
		"Smelting": [],
		"Items": ["Exact"],
		"Tier": 6,
        "Meshes": plate_meshes,
        "Materials":["", "/Game/Materials/VeryHotMetal"],
	},{
		"Name": "Stone",
		"Tier": 0,
		"Items": [],
	},{
		"Name": "BuildingMaterial",
		"Category": "Decoration",
		"Label": "Building Material",
		"Tier": 0,
		"Items": ["Exact"],
		"StackSize": 9999,
		"Tier": 0,
	},{
		"Name": "Sulfur",
		"Category": "Chemical",
		"Label": "Sulfur",
		"Tier": 4,
		"Burnable": {
			"BurnTime": 600
		},
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/DustCrate"],
		"Materials": ["", "/Game/Materials/Sulfur"],
		"Tier": 1,
	},{
		"Name": "Chromium",
		"Label": "Chromium",
		"Smelting": ["ArcFurnace"],
		"Items": ["Dust"],
		"Tier": 3
	},{
		"Name": "Plutonium",
		"Label": "Plutonium",
		"Items": ["Dust", "Block"],
		"BlockLevel": 5,
	},{
		"Name": "Uranium",
		"Label": "Uranium-238",
		"Items": ["Dust"],
	},{
		"Name": "Uranium235",
		"Label": "Uranium-235",
		"Items": ["Dust"],
	},{
		"Name": "Uranium233",
		"Label": "Uranium-233",
		"Items": ["Dust"],
	},{
		"Name": "Uranium233Cell",
		"Category": "Nuclear",
		"Label": "Uranium 233 Cell",
		"Tier": 5,
		"Items": ["Exact"],
		"StackSize": 32,
		"Description":[["NuclearFuel", "common"]],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "UraniumCell",
		"Category": "Nuclear",
		"Label": "Uranium Cell",
		"Tier": 5,
		"Items": ["Exact"],
		"StackSize": 32,
		"Description":[["NuclearFuel", "common"], ["Burnable", "common", uranium_rod_output() * 20]],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "PlutoniumCell",
		"Category": "Nuclear",
		"Label": "Plutonium Cell",
		"Tier": 5,
		"Items": ["Exact"],
		"StackSize": 32,
		"Description":[["NuclearFuel", "common"]],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "DepletedUraniumCell",
		"Category": "Nuclear",
		"Label": "Depleted Uranium Cell",
		"Tier": 5,
		"Items": ["Exact"],
		"StackSize": 32,
		"Description":[["NuclearFuel", "common"]],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "Thorium",
		"Label": "Thorium",
		"Items": ["Dust", "Block"],
		"BlockLevel": 5,
	},{
		"Name": "Steam",
		"Label": "Steam",
		"Items": ["Gas"],
		"Unit": "J",
		"UnitMul": 1,
		"Tier": 2,
	},{
		"Name": "Chlorine",
		"Label": "Chlorine",
		"Items": ["Gas"],
		"Tier": 4,
		"Tier": 2,
	},{
		"Name": "Peat",
		"Category": "Organic",
		"Label": "Peat",
		"Items": ["Exact"],
		"Burnable": {
			"BurnTime": 600
		},
		"Tier": 0,
		"Meshes": ["/Game/Models/Piece"]
	},{
		"Name": "Coal",
		"Category": "Organic",
		"Label": "Coal",
		"Items": ["Exact"],
		"Burnable": {
			"BurnTime": 800
		},
		"Tier": 0,
		"StackSize": 64,
		"Meshes": ["/Game/Models/Piece"],
		"Tier": 0,
	},{
		"Name": "Coke",
		"Category": "Organic",
		"Label": "Coke",
		"Items": ["Exact"],
		"StackSize": 64,
		"Burnable": {
			"BurnTime": 1200
		},
		"Meshes": ["/Game/Models/Piece"],
		"Tier": 1,
	},{
		"Name": "FuelBriquette",
		"Category": "Organic",
		"Label": "FuelBriquette",
		"Items": ["Exact"],
		"StackSize": 64,
		"Burnable": {
			"BurnTime": 1600,
			"Efficiency": 125
		},
		"Meshes": ["/Game/Models/Piece"],
		"Tier": 2,
	},{
		"Name": "NitroBriquette",
		"ItemTier": 5,
		"Category": "Organic",
		"Label": "NitroBriquette",
		"Items": ["Exact"],
		"StackSize": 64,
		"Burnable": {
			"BurnTime": 2400,
			"Efficiency": 200
		},
		"Meshes": ["/Game/Models/Piece"],
		"Tier": 4,
	},{
		"Name": "Creosote",
		"Label": "Creosote",
		"Items": ["Gas"],
		"Burnable": {
			"BurnTime": 800
		},
		"Tier": 0,
		"Meshes": ["/Game/Models/Piece"],
		"Tier": 1,
	},{
		"Name": "ProducerGas",
		"Label": "Producer Gas",
		"Items": ["Gas"],
		"Burnable": {
			"BurnTime": 400
		},
		"Tier": 3,
	},{
		"Name": "CarbonMonoxide",
		"Label": "Carbon Monoxide",
		"Items": ["Gas"],		
		"Burnable": {
			"BurnTime": 200
		},
	},{
		"Name": "SulfuricAcid",
		"ItemTier": 3,
		"Label": "Sulfuric Acid",
		"Items": ["Fluid"],
		"Tier": 4
	},{
		"Name": "NitricAcid",
		"ItemTier": 5,
		"Label": "Nitric Acid",
		"Items": ["Fluid"],
		"Tier": 4,
	},{
		"Name": "Ash",
		"Category": "Chemical",
		"Label": "Ash",
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/DustCrate"],
		"Materials": ["", "/Game/Materials/AshDust"],
		"Tier": 0
	},{
		"Name": "Hydrogen",
		"Label": "Hydrogen",
		"Items": ["Gas"],
		"Burnable": {
			"BurnTime": 500
		},
		"Tier": 3,
	},{
		"Name": "Ethanol",
		"Label": "Ethanol",
		"Items": ["Gas"],
		"Burnable": {
			"BurnTime": 700
		},
		"Tier": 2,
	},{
		"Name": "Methane",
		"Label": "Methane",
		"Items": ["Gas"],
		"Burnable": {
			"BurnTime": 600
		},
		"Tier": 2,
	},{
		"Name": "Ethylene",
		"Label": "Ethylene",
		"Items": ["Gas"],
		"Burnable": {
			"BurnTime": 600
		},
		"Tier": 2,
	},{
		"Name": "Polyethylene",
		"Label": "Polyethylene",
		"Items": ["Sheet"],
		"Tier": 3,
		"Materials":["", "/Game/Materials/Polyethylene"],
	},
	{
		"Name": "Water",
		"Label": "Water",
		"Items": ["Fluid"],
		"Tier": 0
	},{
		"Name": "Glass",
		"Category": "Parts",
		"Label": "Glass",
		"Meshes": ["/Game/Models/GlassCrate"],
		"Materials":["", ""],
		"Items": ["Exact"],
		"Tier": 0,
	},{
		"Name": "Lense",
		"Category": "Parts",
		"Label": "Lense",
		"Items": ["Exact"],
		"Tier": 0,
	},{
		"Name": "Organics",
		"Category": "Organic",
		"Label": "Organics",
		"Items": ["Exact"],
		"Tier": 0,
		"Meshes": ["/Game/Models/Piece"],
		"Description":[["Organics","common"]],
		"Burnable": {
			"BurnTime": 60
		},
	},{
		"Name": "Biomass",
		"Label": "Biomass",
		"Items": ["Fluid"]
	},{
		"Name": "FermentedBiomass",
		"Label": "Fermented Biomass",
		"Items": ["Fluid"]
	},{
		"Name": "Ammonia",
		"Label": "Ammonia",
		"Items": ["Fluid"],
		"Tier": 3,
	},{
		"Name": "RareEarthSludge",
		"Category": "Chemical",
		"Label": "Rare Earth Sludge",
		"Items": ["Exact"],
		"Meshes":["/Game/Models/SpongeCrate"],
        "Materials":["/Game/Materials/GreenPlastic", "/Game/Materials/RareEarthElement"],
	},{
		"Name": "Yttrium",
		"Label": "Yttrium",
		"Items": ["Dust", "Block", "Plate", "Wire"],
		"Smelting": ["InductionFurnace"],
		"Tier": 4,
		"Color": [0.182, 0.174, 0.136],
	},{
		"Name": "Tantalum",
		"Label": "Tantalum",
		"Items": ["Dust", "Block", "Plate", "Wire", "Foil"],
		"Smelting": ["InductionFurnace"],
		"Tier": 5,
		"Color": [0.135, 0.082, 0.034],
	},{
		"Name": "TantalumSludge",
		"Category": "Chemical",
		"Label": "Tantalum Sludge",
		"Items": ["Exact"],
		"Tier": 6,
		"Meshes":["/Game/Models/SpongeCrate"],
        "Materials":["/Game/Materials/GreenPlastic", "/Game/Materials/Tantalum"],
	},{
		"Name": "TantalumSolution",
		"Category": "Chemical",
		"Label": "Tantalum Solution",
		"Items": ["Exact"],
		"Tier": 6,
	},{
		"Name": "Log",
		"Category": "Organic",
		"Label": "Log",
		"Items": ["Exact"],
		"Tier": 0,
		"Burnable": {
			"BurnTime": 200
		},
		"Meshes":["/Game/Models/LogCrate"],
	},{
		"Name": "SiliconOxide",
		"Category": "Chemical",
		"Label": "Silicon Oxide",
		"Items": ["Exact"],
		"Tier": 1,
		"Meshes": ["/Game/Models/CrystalCrate"],
		"Materials" : [
			"",
			"/Game/Materials/SiliconOxide"
		],
	},{
		"Name": "Silicon",
		"Category": "Chemical",
		"Label": "Silicon",
		"Items": ["Exact"],
		"Tier": 3,
		"Meshes": ["/Game/Models/CrystalCrate"],
		"Materials" : [
			"",
			"/Game/Materials/Silicon"
		],
	},{
		"Name": "SiliconMonocrystal",
		"ItemTier": 4,
		"Category": "Parts",
		"Label": "Silicon Monocrystal",
		"Items": ["Exact"],
		"Tier": 3
	},{
		"Name": "DopedSiliconMonocrystal",
		"ItemTier": 5,
		"Category": "Parts",
		"Label": "Doped Silicon Monocrystal",
		"Items": ["Exact"],
		"Tier": 4
	},{
		"Name": "SiliconWafer",
		"Category": "Parts",
		"Label": "Silicon Wafer",
		"Items": ["Exact"],
		"Tier": 4,
		"Meshes": ["/Game/Models/WaferCrate"],
	},{
		"Name": "DopedSiliconWafer",
		"Category": "Parts",
		"Label": "Doped Silicon Wafer",
		"Items": ["Exact"],
		"Tier": 5,
		"Meshes": ["/Game/Models/WaferCrate"],
		"Materials": ["", "/Game/Materials/GrayMirror"]
	},{
		"Name": "Capacitor",
		"Label": "Capacitor",
		"Items": ["Exact"],
		"Tier": 3,
		"Meshes":["/Game/Models/CapacitorCrate"],
		"Category": "Parts",
	},{
		"Name": "Rapeseed",
		"Category": "Organic",
		"Label": "Rapeseed",
		"Items": ["Exact"],
		"Tier": 0
	},{
		"Name": "RapeseedOil",
		"Label": "Rapeseed Oil",
		"Items": ["Fluid"],
		"Tier": 0,
		"Burnable": {
			"BurnTime": 150 * 10
		}
	},{
		"Name": "MineralWater",
		"Label": "Mineral Water",
		"Items": ["Fluid"],
		"Tier": 0
	},{
		"Name": "RawOil",
		"Label": "Raw Oil",
		"Items": ["Fluid"],
		"Tier": 0,
		"Burnable": {
			"BurnTime": 825
		},
		"Tier": 4
	},{
		"Name": "Gasoline",
		"Label": "Gasoline",
		"Items": ["Gas"],
		"Tier": 1,
		"Burnable": {
			"BurnTime": 4600
		},
		"Tier": 4
	},{
		"Name": "Diesel",
		"Label": "Diesel",
		"Items": ["Fluid"],
		"Tier": 1,
		"Burnable": {
			"BurnTime": 6900
		},
		"Tier": 4,
	},{
		"Name": "HighCetaneDiesel",
		"Label": "High Cetane Diesel",
		"Items": ["Fluid"],
		"Tier": 1,
		"Burnable": {
			"BurnTime": 11560
		},
		"Tier": 5
	},{
		"Name": "Superfuel",
		"ItemTier": 5,
		"Label": "Superfuel",
		"Items": ["Fluid"],
		"Tier": 1,
		"Burnable": {
			"BurnTime": 16160
		},
		"Tier": 6
	},{
		"Name": "RocketFuel",
		"ItemTier": 6,
		"Label": "Rocket Fuel",
		"Items": ["Fluid"],
		"Tier": 1,
		"Burnable": {
			"BurnTime": 2300
		},
		"Tier": 4
	},{
		"Name": "HydrocarbonBlend",
		"ItemTier": 6,
		"Label": "Rocket Fuel Hydrocarbon Blend",
		"Items": ["Gas"],
		"Tier": 4,
	},{
		"Name": "OxidizerBlend",
		"ItemTier": 6,
		"Label": "Rocket Fuel Oxidizer Mix",
		"Items": ["Gas"],
		"Tier": 4,
	},
	{
		"Name": "HeavyOil",
		"Label": "Heavy Oil",
		"Items": ["Gas"],
		"Tier": 2,
		"Burnable": {
			"BurnTime": 1560
		}
	},
	{
		"Name": "Battery",
		"ItemTier": 4,
		"Category": "Parts",
		"Label": "Battery Cell",
		"Items": ["Exact"],
		"Tier": 3
	},{
		"Name": "Pumpkin",
		"Category": "Organic",
		"Label": "Pumpkin",
		"Items": ["Exact"],
		"Tier": 0
	},{
		"Name": "Oxygen",
		"Label": "Oxygen",
		"Items": ["Gas"],
		"Tier": 4
	},{
		"Name": "Nitrogen",
		"Label": "Nitrogen",
		"Items": ["Gas"],
		"Tier": 1
	},{
		"Name": "Beryllium",
		"Label": "Beryllium",
		"Items": ["Dust"],
		"Tier": 4
	},{
		"Name": "Helium",
		"Label": "Helium",
		"Items": ["Gas", "Plasma"],
		"Tier": 4
	},{
		"Name": "Salt",
		"Category": "Chemical",
		"Label": "Salt",
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/DustCrate"],
		"Materials": ["", "/Game/Materials/Salt"],
		"Tier": 4
	},{
		"Name": "MicaFlakes",
		"Category": "Chemical",
		"Label": "Mica Flakes",
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/DustCrate"],
		"Materials": ["", "/Game/Materials/MicaFlakes"],
		"Tier": 4
	},{
		"Name": "Circuit",
		"Label": "Circuit",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Circuit": True,
		"Meshes": ["/Game/Models/CircuitCrate"],
		"Tier": 1,
	},{
		"Name": "AdvancedCircuit",
		"ItemTier": 3,
		"Label": "Advanced Circuit",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Circuit": True,
		"Meshes": ["/Game/Models/Circuit2Crate"],
		"Tier": 2,
	},{
		"Name": "Processor",
		"Label": "Processor",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Circuit": True,
		"Meshes": ["/Game/Models/Circuit3Crate"],
		"Tier": 3,
	},{
		"Name": "QuantumCircuit",
		"Label": "Quantum Circuit",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Circuit": True,
		"Meshes": ["/Game/Models/QuantumCircuitCrate"],
		"Tier": 4,
	},{
		"Name": "QuantumProcessor",
		"ItemTier": 4,
		"Label": "Quantum Processor",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Circuit": True,
		"Meshes": ["/Game/Models/Circuit3Crate"],
		"Tier": 5,
	},{
		"Name": "ProductivityModule",
		"Label": "Productivity Module",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Production",
		"Meshes": ["/Game/Models/ProductivityModule/SM_ProductivityModule1"],
		"Materials": [],
		"Module": {"Productivity": 4, "Speed": -5, "Energy": 40},
		"Tier": 2,
	},{
		"Name": "ProductivityModule2",
		"Label": "Productivity Module II",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Production",
		"Meshes": ["/Game/Models/ProductivityModule/SM_ProductivityModule2"],
		"Materials": [],
		"Module": {"Productivity": 6, "Speed": -10, "Energy": 60},
		"Tier": 3,
	},{
		"Name": "ProductivityModule3",
		"Label": "Productivity Module III",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Production",
		"Meshes": ["/Game/Models/ProductivityModule/SM_ProductivityModule3"],
		"Materials": [],
		"Module": {"Productivity": 10, "Speed": -15, "Energy": 80},
		"Tier": 4,
	},{
		"Name": "StorageCore",
		"Label": "Storage Core",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Meshes": ["/Game/Models/QuantumCoreCrate"],
		"Tier": 4,
	},{
		"Name": "QuantumCore",
		"Label": "Quantum Core",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Meshes": ["/Game/Models/QuantumCore/SM_QuantumCoreCrate"],
		"Materials": [],
		"Tier": 4,
	},{
		"Name": "DecisionResonator",
		"ItemTier": 4,
		"Label": "Decision Resonator",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Meshes": ["/Game/Models/QuantumCoreCrate"],
		"Materials": ["/Game/Materials/BlackSteel", "/Game/Materials/ArrowWhite"],
		"Tier": 5,
	},{
		"Name": "BrainMatrix",
		"Label": "Brain Matrix",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Meshes": ["/Game/Models/QuantumCoreCrate"],
		"Tier": 6,
	},{
		"Name": "QuantumBrain",
		"Label": "Quantum Brain",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Circuit": True,
		"Meshes": ["/Game/Models/Circuit3Crate"],
		"Tier": 6,
	},{
		"Name": "Cell",
		"Label": "Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Tier": 3,
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "SynthesisCell",
		"ItemTier": 7,
		"Label": "Synthesis Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Category": "Parts",
		"Tier": 6,
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "Catalyst",
		"Category": "Chemical",
		"Label": "Catalyst Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Tier": 3,
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "UltimateCatalyst",
		"Category": "Chemical",
		"Label": "Ultimate Catalyst Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Tier": 7,
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "AntimatterTrap",
		"Category": "Parts",
		"Label": "Antimatter Trap",
		"StackSize": 32,
		"Items": ["Exact"],
		"Tier": 6,
	},{
		"Name": "EmptyAntimatterTrap",
		"Category": "Parts",
		"Label": "Empty Antimatter Trap",
		"StackSize": 32,
		"Items": ["Exact"],
		"Tier": 6,
	},{
		"Name": "TrapElectrode",
		"ItemTier": 7,
		"Category": "Parts",
		"Label": "Trap Electrode",
		"Items": ["Exact"],
		"Tier": 6,
	},{
		"Name": "ControlCell",
		"Category": "Nuclear",
		"Label": "Control Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "ReflectorCell",
		"Category": "Nuclear",
		"Label": "Reflector Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "ThoriumCell",
		"Category": "Nuclear",
		"Label": "Thorium Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "MixedOxideCell",
		"Category": "Nuclear",
		"Label": "Mixed-Oxide Cell",
		"StackSize": 32,
		"Items": ["Exact"],
		"Meshes": ["/Game/Models/CellCrate"],
	},{
		"Name": "Mercury",
		"Label": "Mercury",
		"Items": ["Fluid"]
	},{
		"Name": "HotMercury",
		"Label": "Hot Mercury",
		"Items": ["Fluid"]
	},{
		"Name": "CarbonPrecursor",
		"ItemTier": 6,
		"Label": "Carbon Precursor",
		"Items": ["Fluid"],
		"Tier": 5,
	},{
		"Name": "CarbonFiber",
		"ItemTier": 6,
		"Category": "Parts",
		"Label": "Carbon Fiber",
		"StackSize": 32,
		"Tier": 5,
		"Items": ["Exact", "Sheet"],
		"Materials":["", "/Game/Materials/CarbonFiber"],
	},{
		"Name": "Graphene",
		"Category": "Parts",
		"Label": "Graphene",
		"StackSize": 32,
		"Items": ["Exact"],
	},{
		"Name": "Composite",
		"ItemTier": 6,
		"Label": "Composite",
		"Smelting": ["InductionFurnace"],
		"Items": tiered_parts_list_no_dust,
		"Tier": 5,
	},{
		"Name": "Neutronium",
		"ItemTier": 7,
		"Label": "Neutronium",
		"Smelting": ["InductionFurnace"],
		"Items": tiered_parts_list_no_dust,
		"Tier": 6,
	},{
		"Name": "Anything",
		"Label": "Anything",
		"Items": ["Exact"],
		"Category": "Signal"
	},{
		"Name": "Everything",
		"Label": "Everything",
		"Items": ["Exact"],
		"Category": "Signal"
	}
]

import string

for a in list(string.ascii_uppercase):
	materials.append({
		"Name": a,
		"Label": a,
		"Items": ["Exact"],
		"Category": "Signal",
	})