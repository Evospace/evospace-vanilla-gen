from Common import *
from MachinesList import *
from MiscGen import *
from PartsList import circuits
import copy

objects_array = []

recipes_blast_furnace = []
recipes_oven = []
recipes_smelter = []
recipes_arc_furnace = []
recipes_macerator = []
recipes_boiler = []
recipes_farm = []
recipes_condens = []
recipes_pump = []
recipes_electrolyzer = []
recipes_cutter = []
recipes_ferm = []
recipes_toolarm = []
recipes_hammer = []
recipes_mixer = []
recipes_chem = []

recipes_sep = []
recipes_press = []

recipes_fission = []

recipes_coil = []

recipes_indu = []

recipes_exch = []
recipes_iexch = []

recipes_combustion = []

recipes_pyro = []

recipes_assembler = []

recipes_industrial_chemreactor = []

recipes_chemical_bath = []

recipes_centrifuge = []
	
recipes_industrial_steam_turbine = []	

recipes_fusion_reactor = []

recipes_industrial_boiler = []


recipes_hand = []

oil_crack = []

def append_recipe(recipe):
	recipes_hand.append(recipe)
	recipes_assembler.append(recipe)

def append_recipe_hand(recipe):
	recipes_hand.append(recipe)	

recipes_industrial_boiler.append({
	"Name":"Boiling",
	"Input": one_item("Water", 2000),
	"Output": no_items(),
	"Ticks" : 200,
})

recipes_industrial_chemreactor.append({
	"Name":"NeutroniumPlate",
	"Input": items([
		["HotNeutroniumPlate"],
		["Mercury", 4000]
	]),
	"Output": items([
		["NeutroniumPlate"],
		["HotMercury", 4000]
	]),
	"Ticks" : 400,
	"Tier": 6,
	"Colors": [[0.5,0.5,0.5],[20,5,0]]
})

recipes_industrial_chemreactor.append({
	"Name":"SynthesisCell",
	"Input": items([
		["Cell"],
		["ProducerGas", 3000]
	]),
	"Output": one_item("SynthesisCell"),
	"Ticks" : 200,
	"Tier": 6
})

recipes_fusion_reactor.append({
	"Name":"HotNeutroniumPlate1",
	"Input": items([
		["SynthesisCell", 50],
		["AntimatterTrap", 1],
	]),
	"Output": items([
		["HotNeutroniumPlate", 25],
		["Cell", 25],
	]),
	"Ticks" : 10000,
	"Tier": 6
})

recipes_fusion_reactor.append({
	"Name":"HotNeutroniumPlate2",
	"Input": items([
		["SynthesisCell", 25],
		["AntimatterTrap", 1],
		["UltimateCatalyst", 1, 0],
	]),
	"Output": items([
		["HotNeutroniumPlate", 25],
		["Cell", 25],
	]),
	"Ticks" : 8750,
	"Tier": 6
})

recipes_smelter.append({
	"Name":"Glass",
	"Input": one_item("SandSurface"),
	"Output": one_item("Glass"),
	"Ticks" : 100,
})


recipes_hand.append({
	"Name":"Portal",
	"Input": one_item("BuildingMaterial", 10),
	"Output": one_item("Portal"),
	"Ticks" : 20,
	"Tier": 0
})

recipes_hand.append({
	"Name":"CircuitBoard",
	"Input": one_item("Log"),
	"Output": one_item("CircuitBoard"),
	"Ticks" : 20,
	"Tier": 1
})

recipes_assembler.append({
	"Name":"CircuitBoard2",
	"Input": items([
		["Log", 1],
		["PolyethyleneSheet", 2]
	]),
	"Output": one_item("CircuitBoard", 4),
	"Ticks" : 20,
	"Tier": 4
})

recipes_assembler.append({
	"Name":"CircuitBoard3",
	"Input": items([
		["CarbonFiberSheet", 1],
		["PolyethyleneSheet", 2],
	]),
	"Output": one_item("CircuitBoard", 8),
	"Ticks" : 20,
	"Tier": 5
})
		
recipes_hand.append({
	"Name":"Circuit",
	"Input": items([
		["CircuitBoard"],
		["Triod", 3]
	]),
	"Output": one_item("Circuit"),
	"Ticks" : 150,
	"Tier": 1,
})

chip_animation = {
	"Mesh": "/Game/Blocks/Assembler/SimpleChip/SK_SimpleChipMechanism.SK_SimpleChipMechanism",
	"Sequence": "/Game/Blocks/Assembler/SimpleChip/A_SimpleChipProduction_Loop.A_SimpleChipProduction_Loop",
	"Manipulators": ["loader_xy", "loader_z", "unloader_xy", "unloader_z", "bond_xy", "bond_z"],
}

recipes_assembler.append({
	"Name":"Circuit2",
	"Input": items([
		["CircuitBoard"],
		["Transistor", 2]
	]),
	"Output": one_item("Circuit"),
	"Ticks" : 200,
	"Tier": 2,
	"Animation": chip_animation,
})

triode_animation = {
	"Mesh": "/Game/Blocks/Constructor/Triode/SK_TriodeMechanism.SK_TriodeMechanism",
	"Sequence": "/Game/Blocks/Constructor/Triode/A_TriodeProduction_Loop.A_TriodeProduction_Loop",
}

recipes_hand.append({
	"Name":"Triod",
	"Input": items([
		["Glass"],
		["CopperWire", 3]
	]),
	"Output": one_item("Triod"),
	"Ticks" : 50,
	"Tier": 1,
	"Animation": triode_animation,
})

recipes_hand.append({
	"Name":"Resistor",
	"Input": items([
		["CoalDust"],
		["CopperWire", 4]
	]),
	"Output": one_item("Resistor", 1),
	"Ticks" : 60,
	"Tier": 1,
})

resistor_animation = {
	"Mesh": "/Game/Blocks/Assembler/Resistor/SK_ResistorMechanism.SK_ResistorMechanism",
	"Sequence": "/Game/Blocks/Assembler/Resistor/A_ResistorProduction_Loop.A_ResistorProduction_Loop",
	"Manipulators": ["die_-1", "die_1", "weld_-1", "weld_1"],
}

recipes_assembler.append({
	"Name":"Resistor2",
	"Input": items([
		["CoalDust"],
		["CopperWire", 3]
	]),
	"Output": one_item("Resistor", 1),
	"Ticks" : 60,
	"Tier": 2,
	"Animation": resistor_animation,
})

recipes_assembler.append({
	"Name":"Resistor3",
	"Input": items([
		["CopperWire", 4],
		["CoalDust"],
		["PolyethyleneSheet"],
	]),
	"Output": one_item("Resistor", 2),
	"Ticks" : 60,
	"Tier": 3,
	"Animation": resistor_animation,
})

recipes_assembler.append({
	"Name":"Resistor4",
	"Input": items([
		["CopperWire", 4],
		["TantalumWire"],
		["PolyethyleneSheet"],
	]),
	"Output": one_item("Resistor", 4),
	"Ticks" : 60,
	"Tier": 5,
	"Animation": resistor_animation,
})

recipes_assembler.append({
	"Name":"Resistor5",
	"Input": items([
		["CopperWire", 6],
		["TantalumWire", 1],
		["CarbonFiberSheet"],
	]),
	"Output": one_item("Resistor", 8),
	"Ticks" : 60,
	"Tier": 5,
	"Animation": resistor_animation,
})

recipes_hand.append({
	"Name":"AdvancedCircuit",
	"Input": items([
		["CircuitBoard"],
		["Resistor", 2],
		["Circuit", 3]
	]),
	"Output": one_item("AdvancedCircuit"),
	"Ticks" : 200,
	"Tier": 2,
})

recipes_assembler.append({
	"Name":"AdvancedCircuit2",
	"Input": items([
		["CircuitBoard"],
		["Transistor", 2],
		["Resistor", 5],
	]),
	"Output": one_item("AdvancedCircuit"),
	"Ticks" : 90,
	"Tier": 2,
	"Animation": chip_animation,
})

recipes_hand.append({
    "Name": "Transistor",
    "Input": items([
        ["Silicon", 1],
        ["CopperWire", 2]
    ]),
    "Output": one_item("Transistor"),
    "Ticks": 80,
    "Tier": 1,
})

recipes_assembler.append({
    "Name": "Transistor2",
    "Input": items([
        ["Silicon", 1],
        ["CopperWire", 3],
        ["PolyethyleneSheet", 1]
    ]),
    "Output": one_item("Transistor", 2),
    "Ticks": 60,
    "Tier": 2,
    "Animation": chip_animation,
})

recipes_assembler.append({
    "Name": "Transistor3",
    "Input": items([
        ["SiliconWafer", 1],
        ["CopperWire", 4],
        ["PolyethyleneSheet", 1]
    ]),
    "Output": one_item("Transistor", 4),
    "Ticks": 60,
    "Tier": 3,
    "Animation": chip_animation,
})

recipes_assembler.append({
    "Name": "Transistor4",
    "Input": items([
        ["DopedSiliconWafer", 1],
        ["CopperWire", 6],
        ["PolyethyleneSheet", 1]
    ]),
    "Output": one_item("Transistor", 8),
    "Ticks": 60,
    "Tier": 4,
    "Animation": chip_animation,
})

recipes_hand.append({
    "Name": "Capacitor",
    "Input": items([
        ["AluminiumFoil", 2],
        ["Log", 1]
    ]),
    "Output": one_item("Capacitor"),
    "Ticks": 160,
    "Tier": 1,
})

def capacitor_animation(variant):
    return {
        "Mesh": f"/Game/Blocks/Assembler/Capacitor/SK_CapacitorMechanism{variant}.SK_CapacitorMechanism{variant}",
        "Sequence": "/Game/Blocks/Assembler/Capacitor/A_CapacitorProduction_Loop.A_CapacitorProduction_Loop",
        "Manipulators": ["elevator_0", "elevator_1", "elevator_2", "gate", "spindle", "press", "shuttle", "dogs", "knife"],
    }

recipes_assembler.append({
    "Name": "Capacitor2",
    "Input": items([
        ["AluminiumFoil", 2],
        ["MicaFlakes", 1]
    ]),
    "Output": one_item("Capacitor", 4),
    "Ticks": 120,
    "Tier": 2,
    "Animation": capacitor_animation("Mica"),
})

recipes_assembler.append({
    "Name": "Capacitor21",
    "Input": items([
        ["PlatinumFoil", 2],
        ["MicaFlakes", 1]
    ]),
    "Output": one_item("Capacitor", 5),
    "Ticks": 120,
    "Tier": 2,
    "Animation": capacitor_animation("Mica"),
})

recipes_assembler.append({
    "Name": "Capacitor3",
    "Input": items([
        ["TantalumFoil", 2],
        ["PolyethyleneSheet", 1]
    ]),
    "Output": one_item("Capacitor", 8),
    "Ticks": 60,
    "Tier": 5,
    "Animation": capacitor_animation(""),
})

recipes_assembler.append({
    "Name": "Capacitor4",
    "Input": items([
        ["TantalumFoil", 3],
		["CarbonFiberSheet", 2],
    ]),
    "Output": one_item("Capacitor", 16),
    "Ticks": 90,
    "Tier": 5,
    "Animation": capacitor_animation("Carbon"),
})

wafer_animation = {
	"Mesh": "/Game/Blocks/Assembler/Wafer/SK_WaferMechanism.SK_WaferMechanism",
	"Sequence": "/Game/Blocks/Assembler/Wafer/A_WaferProduction_Loop.A_WaferProduction_Loop",
	"Manipulators": ["x_carriage", "y_carriage", "ram", "polish_carriage"],
}

recipes_assembler.append({
	"Name":"SiliconWafer",
	"Input": one_item("SiliconMonocrystal"),
	"Output": one_item("SiliconWafer", 16),
	"Ticks" : 200,
	"Tier": 3,
	"Animation": wafer_animation,
})

recipes_assembler.append({
	"Name":"DopedSiliconWafer",
	"Input": one_item("DopedSiliconMonocrystal"),
	"Output": one_item("DopedSiliconWafer", 16),
	"Ticks" : 200,
	"Tier": 4,
	"Animation": wafer_animation,
})

recipes_hand.append({
	"Name":"Processor",
	"Input": items([
		["CircuitBoard"],
		["AdvancedCircuit", 3],
		["Resistor", 5],
	]),
	"Output": one_item("Processor"),
	"Ticks" : 200,
	"Tier": 3,
})

processor_animation = {
	"Mesh": "/Game/Blocks/Assembler/Processor/SK_ProcessorMechanism.SK_ProcessorMechanism",
	"Sequence": "/Game/Blocks/Assembler/Processor/A_ProcessorProduction_Loop.A_ProcessorProduction_Loop",
	"Manipulators": ["wafer_stage", "scanner", "bond_press", "shuttle"],
}

recipes_assembler.append({
	"Name":"Processor1",
	"Input": items([
		["CircuitBoard"],
		["AdvancedCircuit", 2],
		["Capacitor", 2],
	]),
	"Output": one_item("Processor"),
	"Ticks" : 200,
	"Tier": 3,
	"Animation": processor_animation,
})

recipes_assembler.append({
	"Name":"Processor2",
	"Input": items([
		["CircuitBoard"],
		["AdvancedCircuit", 3],
		["SiliconWafer", 1],
		["Capacitor", 3],
	]),
	"Output": one_item("Processor", 2),
	"Ticks" : 200,
	"Tier": 4,
	"Animation": processor_animation,
})

recipes_assembler.append({
	"Name":"Processor3",
	"Input": items([
		["CircuitBoard", 2],
		["AdvancedCircuit", 5],
		["DopedSiliconWafer", 1],
		["Capacitor", 6],
	]),
	"Output": one_item("Processor", 4),
	"Ticks" : 200,
	"Tier": 5,
	"Animation": processor_animation,
})

recipes_hand.append({
	"Name":"QuantumCore",
	"Input":items([
		["YttriumDust", 1],
		["CopperParts", 3]
	]),
	"Output": one_item("QuantumCore"),
	"Ticks" : 100,
	"Tier": 4,
})

quantum_core_animation = {
	"Mesh": "/Game/Blocks/Assembler/QuantumCore/SK_QuantumCoreMechanism.SK_QuantumCoreMechanism",
	"Sequence": "/Game/Blocks/Assembler/QuantumCore/A_QuantumCoreProduction_Loop.A_QuantumCoreProduction_Loop",
	"Manipulators": ["coil_x_carriage", "coil_z_stage", "coil_insertion_head", "cap_crimp_tool", "cap_feed_elevator"],
}

recipes_assembler.append({
	"Name":"QuantumCore",
	"Input":items([
		["YttriumDust", 1],
		["CopperParts", 3]
	]),
	"Output": items([
		["QuantumCore", 1],
		["QuantumCore", 1, True],
	]),
	"Ticks" : 100,
	"Productivity": 10,
	"Tier": 5,
	"Animation": quantum_core_animation,
})

recipes_hand.append({
	"Name":"StorageCore",
	"Input":items([
		["QuantumCore", 8],
		["Processor", 2],
		["StainlessSteelParts", 4]
	]),
	"Output": one_item("StorageCore"),
	"Ticks" : 100,
	"Tier": 4,
})

recipes_hand.append({
	"Name":"QuantumCircuit",
	"Input": items([
		["QuantumCore", 6],
		["Processor", 3],
		["Resistor", 6],
		["Capacitor", 12]
	]),
	"Output": one_item("QuantumCircuit"),
	"Ticks" : 200,
	"Tier": 4,
})

recipes_assembler.append({
	"Name":"QuantumCircuit2",
	"Input": items([
		["QuantumCore", 4],
		["Processor", 2],
		["Resistor", 6],
		["Capacitor", 8]
	]),
	"Output": one_item("QuantumCircuit"),
	"Ticks" : 200,
	"Tier": 4,
})

recipes_assembler.append({
	"Name":"ProductivityModule",
	"Input": items([
		["Circuit", 5],
		["AdvancedCircuit", 5],
	]),
	"Output": one_item("ProductivityModule"),
	"Ticks" : 300,
	"AllowProductivity": False,
	"Tier": 2,
})

recipes_assembler.append({
	"Name":"ProductivityModule2",
	"Input": items([
		["ProductivityModule", 4],
		["AdvancedCircuit", 5],
		["Processor", 5],
	]),
	"Output": one_item("ProductivityModule2"),
	"Ticks" : 600,
	"AllowProductivity": False,
	"Tier": 3,
})

recipes_assembler.append({
	"Name":"ProductivityModule3",
	"Input": items([
		["ProductivityModule2", 4],
		["QuantumCircuit", 1],
		["Processor", 5],
	]),
	"Output": one_item("ProductivityModule3"),
	"Ticks" : 1200,
	"AllowProductivity": False,
	"Tier": 4,
})

recipes_hand.append({
	"Name":"QuantumProcessor",
	"Input": items([
		["QuantumCircuit", 3],
		["DecisionResonator", 1],
		["Capacitor", 6]
	]),
	"Output": one_item("QuantumProcessor"),
	"Ticks" : 200,
	"Tier": 5,
})

recipes_assembler.append({
	"Name":"QuantumProcessor2",
	"Input": items([
		["QuantumCircuit", 2],
		["DecisionResonator", 1],
		["Capacitor", 6],
		["Transistor", 24]
	]),
	"Output": one_item("QuantumProcessor"),
	"Ticks" : 200,
	"Tier": 5,
})

recipes_industrial_chemreactor.append({
	"Name":"PolyethyleneSheet",
	"Input": items([
		["Ethylene", 1000],
		["Catalyst", 1, 0]
	]),
	"Output": one_item("PolyethyleneSheet", 10),
	"Ticks" : 600,
	"Tier": 3,
})

recipes_hand.append({
	"Name":"QuantumBrain",
	"Input": items([
		["QuantumProcessor", 3],
		["BrainMatrix"],
		["Resistor", 10]
	]),
	"Output": one_item("QuantumBrain"),
	"Ticks" : 200,
	"Tier": 6,
})

recipes_assembler.append({
	"Name":"QuantumBrain2",
	"Input": items([
		["QuantumProcessor", 2],
		["BrainMatrix"],
		["Resistor", 10],
		["UltimateCatalyst"]
	]),
	"Output": one_item("QuantumBrain"),
	"Ticks" : 200,
	"Tier": 6,
})

recipes_hand.append({
	"Name":"UltimateCatalyst",
	"Input": items([
		["Cell"],
		["NeutroniumParts", 1],
		["Coke", 10]
	]),
	"Output": one_item("UltimateCatalyst"),
	"Ticks" : 200,
	"Tier": 7,
})

recipes_hand.append({
	"Name":"Catalyst",
	"Input": items([
		["Cell"],
		["CopperWire", 40],
		["CoalDust", 4]
	]),
	"Output": one_item("Catalyst"),
	"Ticks" : 200,
	"Tier": 3
})

recipes_assembler.append({
	"Name":"Catalyst2",
	"Input": items([
		["Cell"],
		["GoldWire", 10],
		["CoalDust", 4]
	]),
	"Output": one_item("Catalyst"),
	"Ticks" : 200,
	"Tier": 4
})

recipes_hand.append({
	"Name": "Led",
	"Input": items([
		["Circuit"],
		["SteelPlate"],
		["CopperWire", 2]
	]),
	"Output": one_item("Led"),
	"Ticks" : 60,
	"Tier": 2
})

recipes_hand.append({
	"Name": "Spotlight",
	"Input": items([
		["SteelPlate", 2],
		["Glass", 2],
		["Circuit"],
		["CopperWire", 4]
	]),
	"Output": one_item("Spotlight"),
	"Ticks" : 60,
	"Tier": 2
})

recipes_hand.append({
	"Name":"Cell",
	"Input": items([
		["AluminiumPlate"],
		["AluminiumParts"]
	]),
	"Output": one_item("Cell"),
	"Ticks": 200,
	"Tier": 3
})

recipes_hand.append({
	"Name":"BasicCoil",
	"Input": items([
		["CopperWire", 16],
		["SteelPlate", 2]
	]),
	"Output": one_item("BasicCoil"),
	"Ticks" : 200,
	"Tier": 2,
})

recipes_hand.append({
	"Name":"AdvancedCoil",
	"Input": items([
		["BasicCoil", 3],
		["StainlessSteelPlate", 2]
	]),
	"Output": one_item("AdvancedCoil"),
	"Ticks" : 200,
	"Tier": 3,
})

recipes_hand.append({
	"Name":"PowerCoil",
	"Input": items([
		["AdvancedCoil", 3],
		["Processor", 2]
	]),
	"Output": one_item("PowerCoil"),
	"Ticks" : 200,
	"Tier": 5,
})

for coil in recipes_hand[-3:]:
	recipes_assembler.append(dict(coil, Animation=motor_animation))

recipes_hand.append({
	"Name":"BasicFrame",
	"Input": items([
		["SteelPlate", 4],
		["SteelParts", 2]
	]),
	"Output": one_item("BasicFrame"),
	"Ticks" : 200,
	"Tier": 2,
})

recipes_hand.append({
	"Name":"ReinforcedFrame",
	"Input": items([
		["BasicFrame", 3],
		["AluminiumParts", 3]
	]),
	"Output": one_item("ReinforcedFrame"),
	"Ticks" : 200,
	"Tier": 3,
})

recipes_hand.append({
	"Name":"ModularFrame",
	"Input": items([
		["ReinforcedFrame", 3],
		["StainlessSteelParts", 5]
	]),
	"Output": one_item("ModularFrame"),
	"Ticks" : 200,
	"Tier": 5,
})

recipes_assembler.append({
	"Name":"Cell2",
	"Input": one_item("DepletedUraniumCell"),
	"Output": one_item("Cell"),
	"Ticks" : 200*3,
	"Tier": 5,
})

recipes_hand.append({
	"Name":"UraniumCell",
	"Input": items([
		["Uranium235Dust", 3],
		["UraniumDust", 20],
		["Cell", 1],
	]),
	"Output": one_item("UraniumCell"),
	"Ticks" : 200,
	"Tier": 5,
})

recipes_hand.append({
	"Name":"ThoriumCell",
	"Input": items([
		["ThoriumDust", 40],
		["Cell", 1],
	]),
	"Output": one_item("ThoriumCell"),
	"Ticks" : 200,
	"Tier": 6,
})

recipes_hand.append({
	"Name":"Uranium233Cell",
	"Input": items([
		["Uranium233Dust", 3],
		["Cell", 1],
	]),
	"Output": one_item("Uranium233Cell"),
	"Ticks" : 200,
	
})

recipes_hand.append({
	"Name":"PlutoniumCell",
	"Input": items([
		["PlutoniumDust", 3],
		["Cell", 1],
	]),
	"Output": one_item("PlutoniumCell"),
	"Ticks" : 200,
	
})

recipes_assembler.append({
	"Name":"Battery",
	"Input": items([
		["SulfuricAcid", 100],
		["CopperParts"],
		["SteelPlate"]
	]),
	"Output": one_item("Battery"),
	"Ticks" : 200,
	"Tier": 4,
})

recipes_assembler.append({
	"Name":"SteelRail2",
	"Input": items([
		["SteelPlate", 2],
		["SteelParts", 3],
		["Log", 4],
		["Creosote", 100]
	]),
	"Output": one_item("SteelRail"),
	"Ticks" : 20,
	"Tier": 2,
})

recipes_assembler.append({
	"Name":"RocketPad",
	"Input": items([
		["ReinforcedFrame", 60],
		["TitaniumPlate", 200],
		["TitaniumRobotArm", 2],
		["QuantumCircuit", 16],
	]),
	"Output": one_item("RocketPad"),
	"Ticks" : 1200,
	"Tier": 6,
})

recipes_hand.append({
	"Name": "SatelliteAntenna",
	"Input": items([
		["SteelPlate", 20],
		["CopperWire", 20],
		["Circuit", 4],
	]),
	"Output": one_item("SatelliteAntenna"),
	"Ticks" : 400,
	"Tier": 3,
})

recipes_assembler.append({
	"Name":"TrapElectrode",
	"Input": one_item("GoldPlate", 20),
	"Output": one_item("TrapElectrode"),
	"Ticks" : 200,
	"Tier": 6,
})

recipes_assembler.append({
	"Name":"EmptyAntimatterTrap",
	"Input": items([
		["AdvancedCoil", 15],
		["PowerCoil", 5],
		["TrapElectrode", 5],
		["QuantumCircuit", 6],
	]),
	"Output": one_item("EmptyAntimatterTrap"),
	"Ticks" : 400,
	"Tier": 6,
})

recipes_assembler.append({
	"Name":"AntimatterCollector",
	"Input": items([
		["ReinforcedFrame", 40],
		["CompositePlate", 60],
		["PowerCoil", 40],
		["QuantumCircuit", 16],
	]),
	"Output": one_item("AntimatterCollector"),
	"Ticks" : 1200,
	"Tier": 7,
})

recipes_assembler.append({
	"Name":"CompositePlate",
	"Input": items([
		["TitaniumPlate", 1],
		["CarbonFiberSheet", 1],
		["PolyethyleneSheet", 1]
	]),
	"Output": one_item("CompositePlate"),
	"Ticks" : 300,
	"Tier": 6,
})

recipes_assembler.append({
	"Name":"CompositePlate2",
	"Input": items([
		["TitaniumPlate", 1],
		["CarbonFiberSheet", 1],
		["PolyethyleneSheet", 1],
		["NeutroniumPlate", 1]
	]),
	"Output": one_item("CompositePlate", 4),
	"Ticks" : 300,
	"Tier": 7,
})

recipes_hand.append({
	"Name":"ReflectorCell",
	"Input": items([
		["Cell"],
		["BerylliumDust", 3]
	]),
	"Output": one_item("ReflectorCell"),
	"Ticks" : 100,
})

recipes_hand.append({
	"Name":"PlatinumReflector",
	"Input": items([
		["Cell"],
		["PlatinumFoil"]
	]),
	"Output": one_item("PlatinumReflector"),
	"Ticks" : 100,
	"Tier": 6
})

recipes_hand.append({
	"Name":"BrainMatrix",
	"Input": items([
		["CarbonFiberSheet"],
		["PlatinumFoil"]
	]),
	"Output": one_item("BrainMatrix"),
	"Ticks" : 100,
	"Tier": 6
})

recipes_hand.append({
	"Name":"DecisionResonator",
	"Input": items([
		["StainlessSteelParts", 1],
		["CopperWire", 16],
		["MicaFlakes"]
	]),
	"Output": one_item("DecisionResonator"),
	"Ticks" : 100,
	"Tier": 5
})

recipes_assembler.append({
	"Name":"DecisionResonator2",
	"Input": items([
		["StainlessSteelParts", 2],
		["CopperWire", 32],
		["RubyCrystal"]
	]),
	"Output": one_item("DecisionResonator", 2),
	"Ticks" : 100,
	"Tier": 5
})

recipes_assembler.append({
	"Name":"DecisionResonator3",
	"Input": items([
		["StainlessSteelParts", 2],
		["CopperWire", 32],
		["SiliconWafer"],
		["CompositePlate"]
	]),
	"Output": one_item("DecisionResonator", 2),
	"Ticks" : 100,
	"Tier": 5
})

recipes_assembler.append({
	"Name":"DecisionResonator4",
	"Input": items([
		["StainlessSteelParts", 2],
		["CopperWire", 128],
		["DopedSiliconWafer"],
		["CompositePlate"]
	]),
	"Output": one_item("DecisionResonator", 4),
	"Ticks" : 100,
	"Tier": 5
})

#TODO: remove
append_recipe({
	"Name":"ControlCell",
	"Input":  items([
		["Cell"],
		["YttriumDust", 3]
	]),
	"Output": one_item("ControlCell"),
	"Ticks" : 100,
})

recipes_condens.append({
	"Name":"Water",
	"Input": no_items(),
	"Output": one_item("Water", 500),
	"Ticks" : 40,
})

recipes_condens.append({
	"Name":"Nitrogen",
	"Input": no_items(),
	"Output" :one_item("Nitrogen", 500),
	"Ticks" : 20,
})

recipes_farm.append({
	"Name": "Log",
	"Input": one_item("Water", 1000),
	"Output": one_item("Log", 15),
	"Ticks" : 1200,
})

recipes_farm.append({
	"Name": "Pumpkin",
	"Input": one_item("Water", 1000),
	"Output": one_item("Pumpkin", 15),
	"Ticks" : 1200,
})

recipes_farm.append({
	"Name": "GrassSurface",
	"Input": items([
		["Water", 1000],
		["DirtSurface", 15],
	]),
	"Output": one_item("GrassSurface", 15),
	"Ticks" : 1200,
})

recipes_farm.append({
	"Name": "Rapeseed",
	"Input": one_item("Water", 1000),
	"Output": one_item("Rapeseed", 15),
	"Ticks" : 1200,
})

recipes_centrifuge.append({
	"Name":"DepletedUraniumCell",
	"Input": one_item("DepletedUraniumCell"),
	"Output": items([
		["PlutoniumDust", 1, True],
	]),
	"Ticks" : 2000,
	"Productivity": 10,
	"Tier": 5,
})

recipes_fission.append({
	"Name":"UraniumCell",
	"Input": one_item("UraniumCell"),
	"Output": one_item("DepletedUraniumCell"),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 100,
})

recipes_fission.append({
	"Name":"UraniumCell2",
	"Input": items([
		["UraniumCell", 2],
		["ControlCell", 1, 0],
	]),
	"Output": one_item("DepletedUraniumCell", 2),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 220,
})

recipes_fission.append({
	"Name":"UraniumCell3",
	"Input": items([
		["UraniumCell", 3],
		["ControlCell", 1, 0],
	]),
	"Output": one_item("DepletedUraniumCell", 3),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 330,
})

recipes_fission.append({
	"Name":"UraniumCell4",
	"Input": items([
		["UraniumCell", 3],
		["ControlCell", 5, 0],
	]),
	"Output": one_item("DepletedUraniumCell", 3),
	"Ticks" : uranium_rod_output() / fission_output() * 2,
	"EnergyProductionPercent": 165,
})

recipes_fission.append({
	"Name":"ControlCell",
	"Input": items([
		["UraniumCell", 1],
		["ControlCell", 1, 0],
	]),
	"Output": one_item("DepletedUraniumCell"),
	"Ticks" : uranium_rod_output() / fission_output() * 1.8,
	"EnergyProductionPercent": 50,
})

recipes_fission.append({
	"Name":"ControlCell3",
	"Input": items([
		["UraniumCell", 1],
		["ControlCell", 3, 0],
	]),
	"Output": one_item("DepletedUraniumCell"),
	"Ticks" : uranium_rod_output() / fission_output() * 3.24,
	"EnergyProductionPercent": 25,
})

recipes_fission.append({
	"Name":"ThoriumCell",
	"Input": items([
		["UraniumCell", 3],
		["ReflectorCell", 1, 0],
		["ThoriumCell", 2],
	]),
	"Output": items([
		["DepletedUraniumCell", 3],
		["Uranium233Cell", 2],
	]),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 3,
})

recipes_fission.append({
	"Name":"PlutoniumCell",
	"Input": items([
		["PlutoniumCell", 1],
		["ReflectorCell", 1, 0],
		["ThoriumCell", 3],
	]),
	"Output": items([
		["Uranium233Cell", 3],
		["DepletedUraniumCell", 1],
	]),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 3,
})

recipes_fission.append({
	"Name":"PlutoniumCell2",
	"Input": items([
		["PlutoniumCell", 1],
		["ReflectorCell", 2, 0],
		["ThoriumCell", 6],
	]),
	"Output": items([
		["Uranium233Cell", 6],
		["DepletedUraniumCell", 1],
	]),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 3,
})

recipes_fission.append({
	"Name":"Uranium233Cell",
	"Input": items([
		["Uranium233Cell", 1],
		["ControlCell", 1, 0],
	]),
	"Output": one_item("DepletedUraniumCell"),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 330,
})

recipes_fission.append({
	"Name":"Uranium233Cell2",
	"Input": items([
		["Uranium233Cell", 2],
		["ControlCell", 1, 0],
	]),
	"Output": one_item("DepletedUraniumCell", 2),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 726,
})

recipes_fission.append({
	"Name":"Uranium233Cell3",
	"Input": items([
		["Uranium233Cell", 4],
		["ControlCell", 1, 0],
	]),
	"Output": one_item("DepletedUraniumCell", 4),
	"Ticks" : uranium_rod_output() / fission_output(),
	"EnergyProductionPercent": 1452,
})

recipes_electrolyzer.append({
	"Name":"Hydrogen",
	"Input": one_item("Water", 800),
	"Output": one_item("Hydrogen", 400),
	"Ticks" : 200,
	"Tier": 4,
})
recipes_electrolyzer.append({
	"Name":"Oxygen",
	"Input": one_item("Water", 800),
	"Output": one_item("Oxygen", 200),
	"Ticks" : 200,
	"Tier": 4,
})
recipes_electrolyzer.append({
	"Name":"CinnabarDust",
	"Input": one_item("CinnabarDust", 2),
	"Output": items([
		["Sulfur", 1],
		["Mercury", 200],
	]),
	"Ticks" : 200,
	"Tier":2,
})
recipes_boiler.append({
	"Name": "Boiling",
	"Input": one_item("Water", 50),
	"Output": no_items(),
	"Ticks" : 200,
	"Loss": 10,
})

for item, mul in [["Coal", 1], ["CoalDust", 1], ["CoalOreDust", 1], ["CoalOreGravel", 1.5], ["CoalOreImpureGravel", 1.5], ["CoalOre", 2]]:
	recipes_oven.append({
		"Name": item+"ToCoke",
		"Input": one_item(item, 10),
		"Output": items([
			["Coke", 10 * mul],
			["Creosote", 500 * mul],
		]),
		"Ticks": 5*2*20*3 * mul,
	})

recipes_oven.append({
	"Name": "LogToCoal",
	"Input": one_item("Log", 10),
	"Output": items([
		["Coal", 10],
		["Creosote", 250],
	]),
	"Ticks": 5*2*20*3,
})

recipes_oven.append({
	"Name": "OrgToCoal",
	"Input": one_item("Organics", 10),
	"Output": items([
		["Coal", 2],
		["Creosote", 100],
	]),
	"Ticks": 2*2*20*3,
})

recipes_mixer.append({
	"Name": "FuelBriquette",
	"Input": items([
		["CoalDust", 4],
		["Creosote", 250],
	]),
	"Output": one_item("FuelBriquette", 3),
	"Ticks" : 200,
	"Tier": 2,
})

recipes_blast_furnace.append({
	"Name": "IronSmelting",
	"Input": items([
		["Coke", 10],
		["IronDustOrPlate", 10],
	]),
	"Output": one_item("SteelPlate", 10),
	"Ticks" : 10*5*20*2
})
recipes_mixer.append({
	"Name": "SSCraft",
	"Input": items([
		["IronDust", 4],
		["ChromiumDust", 1],
	]),
	"Output": one_item("StainlessSteelDust", 4),
	"Ticks" : 400,
})

recipes_mixer.append({
	"Name": "BuildingMaterial2",
	"Input": items([
		["RockOrGravel"],
		["SandSurface"],
		["Water", 500]
	]),
	"Output": one_item("BuildingMaterial", 10),
	"Ticks" : 60,
	"Tier": 2,
})

recipes_mixer.append({
	"Name": "SulfurConcrete",
	"Input": items([
		["RockOrGravel"],
		["SandSurface"],
		["Sulfur", 2]
	]),
	"Output": one_item("BuildingMaterial", 20),
	"Ticks" : 60,
	"Tier": 2,
})

recipes_mixer.append({
	"Name": "BuildingMaterial3",
	"Input": items([
		["RockOrGravel"],
		["SandSurface"],
		["Water", 500],
		["SteelParts", 2]
	]),
	"Output": one_item("BuildingMaterial", 20),
	"Ticks" : 60,
	"Tier": 3,
})

recipes_mixer.append({
	"Name": "BuildingMaterial4",
	"Input": items([
		["RockOrGravel"],
		["SandSurface"],
		["Water", 500],
		["TitaniumParts", 2]
	]),
	"Output": one_item("BuildingMaterial", 40),
	"Ticks" : 60,
	"Tier": 4,
})

recipes_mixer.append({
	"Name": "BuildingMaterial5",
	"Input": items([
		["RockOrGravel"],
		["SandSurface"],
		["Water", 500],
		["CompositeParts", 2]
	]),
	"Output": one_item("BuildingMaterial", 80),
	"Ticks" : 60,
	"Tier": 5,
})

recipes_mixer.append({
	"Name": "BuildingMaterial6",
	"Input": items([
		["RockOrGravel"],
		["SandSurface"],
		["Water", 500],
		["NeutroniumParts", 2]
	]),
	"Output": one_item("BuildingMaterial", 160),
	"Ticks" : 60,
	"Tier": 6,
})

recipes_mixer.append({
	"Name": "PreparedTitaniumOxideCraft",
	"Input": items([
		["TitaniumOxideDust", 1],
		["Coke", 2],
	]),
	"Output": one_item("PreparedTitaniumOxideDust"),
	"Ticks" : 200,
	"Scaled": False,
	"Tier": 5,
})

recipes_sep.append({
	"Name": "PlutoniumDust",
	"Input": one_item("DepletedUraniumCell"),
	"Output": items([
		["Cell", 1],
		["PlutoniumDust", 1, True],
	]),
	"Ticks": 400,
	"Productivity": 50,
	"Tier": 5,
})	

recipes_sep.append({
	"Name":"Sand",
	"Input": one_item("SandSurface"),
	"Output": one_item("SiliconOxide"),
	"Ticks" : 100
})

recipes_arc_furnace.append({
	"Name": "SandSurfaceSmelting",
	"Input": one_item("SandSurface", 10),
	"Output": one_item("Glass", 10),
	"Ticks" : 100
})	

for material in materials:
	if "Items" in material and "Plate" in material["Items"]:
		if "Smelting" in material and "ArcFurnace" in material["Smelting"]:
			mul = 10 if (material["Name"] == "Iron" or material["Name"] == "Gold" or material["Name"] == "Copper") else 1
			recipes_arc_furnace.append({
				"Name": material["Name"] + "Plate",
				"Input": one_item(material["Name"] + "Dust", mul),
				"Output": one_item(material["Name"] + "Plate", mul),
				"Tier": extract_tier(material),
				"Ticks" : 240,
			})

recipes_macerator.append({
	"Name": "Pumpkin",
	"Input": one_item("Pumpkin"),
	"Output": one_item("Organics"),
	"Tier": 0,
	"Ticks" : 200
})

recipes_macerator.append({
	"Name": "Rapeseed",
	"Input": one_item("Rapeseed", 2),
	"Output": one_item("Organics"),
	"Tier": 0,
	"Ticks" : 200
})

recipes_electrolyzer.append({
	"Name": "MalachiteCrystal",
	"Input": one_item("MalachiteCrystal"),
	"Output": items([
		["MalachiteDust", 3],
		["BerylliumDust"]
	]),
	"Tier": 3,
	"Ticks" : 80,
})

recipes_electrolyzer.append({
	"Name": "ThorianiteCrystal",
	"Input": one_item("ThorianiteCrystal"),
	"Output": items([
		["UraniumDust", 3],
		["Uranium235Dust"]
	]),
	"Tier": 3,
	"Ticks" : 80,
})

for material in ["Ruby"]:
	recipes_macerator.append({
		"Name": material+"Crystal",
		"Input": one_item(material+"Crystal"),
		"Output": one_item(material+"Dust", 4),
		"Tier": 3,
		"Ticks" : 80,
	})
recipes_macerator.append({
	"Name": "Coal",
	"Input": one_item("Coal"),
	"Output": one_item("CoalDust"),
	"Ticks" : 100,
	"Tier": 0
})

recipes_macerator.append({
	"Name": "GravelToSand",
	"Input": one_item("GravelSurface"),
	"Output": one_item("SandSurface"),
	"Ticks" : 100
})

recipes_hammer.append({
	"Name": "StoneToGravel",
	"Input": one_item("AnyStone"),
	"Output": one_item("GravelSurface"),
	"Tier": 1,
	"Ticks": 100,
})

recipes_pump.append({
	"Name":"Water",
	"Input": no_items(),
	"Output": no_items(),
	"Icon": "Water",
	"Ticks" : 6*20,
})

recipes_indu.append({
	"Name":"Steel",
	"Input": items([
		["IronDustOrPlate", 10],
		["AnyCarbon", 5],
		["Oxygen", 1000]
	]),
	"Output": items([
		["SteelPlate", 10]
	]),
	"Ticks" : 200,
})

recipes_indu.append({
	"Name":"RawHotMercury",
	"Input": items([
			["CinnabarDust", 10]
		]),
	"Output": items([
			["HotMercury", 1000]
		]),
	"Ticks" : 200,
})

recipes_indu.append({
	"Name":"SiliconMonocrystal",
	"Input": items([
			["Silicon", 16],
			["Mercury", 1000]
		]),
	"Output": items([
			["SiliconMonocrystal"],
			["HotMercury", 1000]
		]),
	"Ticks" : 2000,
})

recipes_indu.append({
	"Name":"DopedSiliconMonocrystal",
	"Input": items([
			["Silicon", 16],
			["PlatinumDust", 1],
			["Mercury", 1000]
		]),
	"Output": items([
			["DopedSiliconMonocrystal"],
			["HotMercury", 1000]
		]),
	"Ticks" : 3000,
})

recipes_indu.append({
	"Name":"TantalumSludge",
	"Input": items([
			["TantalumSludge", 2],
			["AluminiumDust", 6],
			["Mercury", 1000]
		]),
	"Output": items([
			["TantalumPlate"],
			["HotMercury", 1000]
		]),
	"Ticks" : 200,
	"Tier": 5
})

recipes_indu.append({
	"Name":"SpongeToPlate",
	"Input": items([
			["TitaniumSponge"],
			["Mercury", 1000]
		]),
	"Output": items([
			["TitaniumPlate"],
			["HotMercury", 1000]
		]),
	"Tier": 5,
	"Ticks" : 200 * 2,
})

for material in materials:
	if "Smelting" in material and "InductionFurnace" in material["Smelting"] and "Dust" in material["Items"]:
		m_name = material["Name"]
		recipe = {
			"Name": m_name+"Dust",
			"Input": items([
				[m_name + "Dust"],
				["Mercury", 300]
			]),
			"Output": items([
				[m_name + "Plate"],
				["HotMercury", 300]
			]),
			"Tier": 5,
			"Ticks" : 200,
		}
		recipes_indu.append(recipe)

recipes_sep.append({
	"Name":"SiliconOxide",
	"Input": one_item("SandSurface", 2),
	"Output": one_item("SiliconOxide"),
	"Ticks" : 10*20
})

recipes_mixer.append({
	"Name": "Organics",
	"Input": items([
		["Organics", 1],
		["Water", 500],
	]),
	"Output": one_item("Biomass", 500),
	"Ticks": 200,
})
recipes_electrolyzer.append({
	"Name": "ElectrolyzerPyriteDust",
	"Input": one_item("PyriteDust", 2),
	"Output": items([
		["IronDust", 1],
		["Sulfur", 1],
	]),
	"Ticks": 200,
	"Tier":2,
})	
recipes_electrolyzer.append({
	"Name": "ElectrolyzerChalcopyriteDust",
	"Input": one_item("ChalcopyriteDust", 2),
	"Output": items([
		["CopperDust", 1],
		["Sulfur", 1],
	]),
	"Ticks": 100*2,
	"Tier":2,
})
recipes_electrolyzer.append({
	"Name": "ElectrolyzerMagnetiteDust",
	"Input": one_item("MagnetiteDust", 2),
	"Output": items([
		["IronDust", 1],
		["Oxygen", 1000],
	]),
	"Ticks": 200,
	"Tier":2,
})
recipes_electrolyzer.append({
	"Name": "ElectrolyzerMalachiteDust",
	"Input": one_item("MalachiteDust", 2),
	"Output": items([
		["CopperDust", 1],
		["Oxygen", 1000],
	]),
	"Ticks": 200,
	"Tier":2,
})
recipes_electrolyzer.append({
	"Name": "ElectrolyzerBauxiteDust",
	"Input": one_item("BauxiteDust", 12),
	"Output": items([
		["AluminiumOxideDust", 6],
		["TitaniumOxideDust", 1],
		["Oxygen", 5000],
	]),
	"Ticks": 200,
	"Tier":2,
})
recipes_electrolyzer.append({
	"Name": "ElectrolyzerRubyDust",
	"Input": one_item("RubyDust", 8),
	"Output": items([
		["AluminiumOxideDust", 4],
		["ChromiumDust", 1, True],
		["Oxygen", 3000],
	]),
	"Ticks": 200,
	"Tier":2,
	"Productivity": 25,
})

recipes_electrolyzer.append({
	"Name":"AluminiumOxideDust",
	"Input": one_item("AluminiumOxideDust"),
	"Output": one_item("AluminiumDust"),
	"Ticks" : 200,
	"Tier":2,
})

recipes_electrolyzer.append({
	"Name":"SandElectrolyze",
	"Input": one_item("SiliconOxide"),
	"Output": one_item("Silicon"),
	"Ticks" : 200,
	"Tier":2,
})

recipes_electrolyzer.append({
	"Name":"SaltElectrolyze",
	"Input": one_item("Salt"),
	"Output": one_item("Chlorine", 1000),
	"Ticks" : 200,
	"Tier":2,
})


recipes_hand.append({
	"Name": "Dirt",
	"Input": items([
		["SandSurface"],
		["Organics"]
	]),
	"Output": one_item("DirtSurface"),
	"Ticks" : 200
})

recipes_ferm.append({
	"Name": "Rapseed",
	"Input": one_item("Rapeseed", 10),
	"Output": one_item("RapeseedOil", 800),
	"Ticks" : 200
})

recipes_ferm.append({
	"Name": "MethaneFromBiomass",
	"Input": one_item("Biomass", 500),
	"Output": items([
		["Methane", 750],
		["FermentedBiomass", 500],
	]),
	"Ticks" : 200
})

recipes_ferm.append({
	"Name": "MethaneFromPumpkin",
	"Input": one_item("Pumpkin"),
	"Output": one_item("Methane", 300),
	"Ticks" : 200
})


recipes_industrial_chemreactor.append({
	"Name": "MineralWater",
	"Input": one_item("Water", 1000),
	"Output": one_item("Salt"),
	
	"Ticks" : 400,
})

recipes_industrial_chemreactor.append({
	"Name": "HotMercury",
	"Input": one_item("HotMercury", 1000),
	"Output": one_item("Mercury", 1000),
	"Ticks" : 600,
	"Colors": [[20,5,0],[0.5,0.5,0.5]]
})

recipes_industrial_chemreactor.append({
	"Name": "TitaniumTetrachloride",
	"Input": items([
		["PreparedTitaniumOxideDust", 1],
		["Chlorine", 1000],
	]),
	"Output": one_item("TitaniumTetrachloride", 1000),
	"Ticks" : 200,
	"Colors": [[0.8,0.8,0,0.3],[.3,0,0.3]],
	"Tier": 5,
})

recipes_industrial_chemreactor.append({
	"Name": "TitaniumSponge",
	"Input": items([
		["TitaniumTetrachloride", 1000],
		["AluminiumDust", 1],
	]),
	"Output": one_item("TitaniumSponge"),
	"Ticks" : 200,
	"Tier": 5,
})

oil_crack.append({
	"Name": "RawOil",
	"Input": one_item("RawOil", 7500),
	"Output": {"Items": oil_crack_recipe(-1, 7500)},
	
	"Ticks" : 500,
	"Tier": 4
})

recipes_industrial_chemreactor.append({
	"Name": "ProducerGas",
	"Input": one_item("CoalDust"),
	"Output": items([
		["Ash"],
		["ProducerGas", 200]
	]),
	"Ticks" : 400,
	"Tier": 3,
})

recipes_pyro.append({
	"Name": "Coal",
	"Input": one_item("Coal"),
	"Output": items([
		["Coke", 1],
		["RawOil", 150],
	]),
	"Ticks" : 400,
	"Tier": 3,
})

recipes_pyro.append({
	"Name": "CoalDust",
	"Input": one_item("CoalDust"),
	"Output": items([
		["Coke", 1],
		["RawOil", 70],
	]),
	"Ticks" : 400,
	"Tier": 3,
})

recipes_pyro.append({
	"Name": "HeavyOilPyrolysis",
	"Input": one_item("HeavyOil", 1000),
	"Output": items([
		["ProducerGas", 1300],
		["Ash", 2],
	]),
	"Ticks" : 200,
	"Tier": 3,
})

for i in range(0, len(oil_crack_array(0))):
	recipes_pyro.append({
		"Name": "RawOil"+str(i),
		"Input": one_item("RawOil", 2000),
		"Output": {"Items": oil_crack_recipe(i, 2000)},
		"Ticks" : 120,
		"Tier": 3,
	})

recipes_pyro.append({
	"Name": "Methane2",
	"Input": one_item("Methane", 800*5),
	"Output": one_item("ProducerGas", 500*5),
	"Ticks" : 200,
	"Tier": 3,
})
recipes_pyro.append({
	"Name": "FbToAmmonia",
	"Input": one_item("FermentedBiomass", 1000),
	"Output": items([
		["Ammonia", 500],
		["Ash"]
	]),
	"Tier": 3,
	"Ticks" : 200,
	"Tier": 3,
})
recipes_pyro.append({
	"Name": "FbToEthanol",
	"Input": one_item("FermentedBiomass", 1000),
	"Output": items([
		["Ethanol", 200],
		["Ash", 2]
	]),
	"Tier": 4,
	"Ticks" : 200,
	"Tier": 3,
})
recipes_industrial_chemreactor.append({
	"Name": "HydrocarbonBlend",
	"Input": items([
		["Ethanol", 2000],
		["Gasoline", 4000],
		["Catalyst", 1, 0],
	]),
	"Output": one_item("HydrocarbonBlend", 6000),
	"Ticks" : 200,
	"Colors": [[0.3,0.2,0,1],[1,1,0.5,1]],
	"Tier": 6
})

recipes_industrial_chemreactor.append({
	"Name": "HydrocarbonBlend2",
	"Input": items([
		["Ethanol", 2000],
		["Gasoline", 3000],
		["UltimateCatalyst", 1, 0],
	]),
	"Output": one_item("HydrocarbonBlend", 5000),
	"Ticks" : 200,
	"Colors": [[0.3,0.2,0,1],[1,1,0.5,1]],
	"Tier": 7
})

recipes_industrial_chemreactor.append({
	"Name": "OxidizerBlend",
	"Input": items([
		["Chlorine", 1000],
		["Ammonia", 1000],
		["Catalyst", 1, 0],
	]),
	"Output": one_item("OxidizerBlend", 1800),
	"Ticks" : 200,
	"Colors": [[0.3,0.2,0,1],[1,1,0.5,1]],
	"Tier": 6
})

recipes_industrial_chemreactor.append({
	"Name": "OxidizerBlend2",
	"Input": items([
		["Chlorine", 1000],
		["Ammonia", 1000],
		["UltimateCatalyst", 1, 0],
	]),
	"Output": one_item("OxidizerBlend", 2000),
	"Ticks" : 200,
	"Colors": [[0.3,0.2,0,1],[1,1,0.5,1]],
	"Tier": 7
})

recipes_industrial_chemreactor.append({
	"Name": "RocketFuel",
	"Input": items([
		["HydrocarbonBlend", 6000],
		["OxidizerBlend", 2000],
	]),
	"Output": one_item("RocketFuel", 6000),
	"Ticks" : 200*3,
	"Colors": [[0.3,0.2,0,1],[1,1,0.5,1]],
	"Tier": 6
})

recipes_industrial_chemreactor.append({
	"Name": "Ethylene",
	"Input": items([
		["ProducerGas", 1000],
		["Catalyst", 1, 0],
	]),
	"Output": one_item("Ethylene", 1000),
	"Ticks" : 200,
	"Colors": [[0.2,0.2,0.2,0.5],[0.2,0.5,0.2,0.5]]
})

recipes_industrial_chemreactor.append({
	"Name": "Sulfur",
	"Input": items([
		["HeavyOil", 150],
		["Water", 250],
	]),
	"Output": one_item("Sulfur"),
	"Ticks" : 200,
	"Colors": [[0.0,0.2,0.0,0.9],[0.0,0.0,0.0,0.2]],
	"Tier": 4,
})

recipes_industrial_chemreactor.append({
	"Name": "SulfuricAcid",
	"Input": items([
		["Sulfur", 1],
		["Water", 1000],
		["Catalyst", 1, 0],
	]),
	"Output": one_item("SulfuricAcid", 300),
	"Ticks" : 200,
	"Colors": [[0.0,0.0,0.3,0.2],[0.8,0.8,0.1,0.3]],
	"Tier": 3,
})

recipes_industrial_chemreactor.append({
	"Name": "RapeseedOil",
	"Input": items([
		["RapeseedOil", 1000],
		["Ethanol", 150],
		["Catalyst", 1, 0]
	]),
	"Output": one_item("Diesel", 400),
	"Ticks" : 400,
	"Colors": [[0.4,0.4,0.0,1.0],[0.4,0.4,0.0,0.15]]
})

recipes_industrial_chemreactor.append({
	"Name": "Hydrogen",
	"Input": one_item("ProducerGas", 1000),
	"Output": one_item("Hydrogen", 750),
	"Ticks" : 200
})

recipes_industrial_chemreactor.append({
	"Name": "Coal",
	"Input": one_item("Ash", 3),
	"Output": one_item("Coal"),
	"Ticks" : 10
})

recipes_industrial_chemreactor.append({
	"Name": "Ammonia",
	"Input": items([
		["Nitrogen", 250],
		["Hydrogen", 750]
	]),
	"Output": one_item("Ammonia", 1000),
	"Ticks" : 200,
	"Colors": [[0.4,0.4,0.8,0.5],[0.5,0.2,0.5,0.3]]
})

recipes_industrial_chemreactor.append({
	"Name": "CarbonMonoxide",
	"Input": items([
		["CoalDust"],
		["Oxygen", 500]
	]),
	"Output": one_item("CarbonMonoxide", 250),
	"Ticks" : 100
})

recipes_industrial_chemreactor.append({
	"Name": "AmmoniumChloride",
	"Input": items([
		["Ammonia", 500],
		["Chlorine", 500]
	]),
	"Output": one_item("AmmoniumChloride"),
	"Ticks" : 100,
	"Tier": 5,
})

recipes_industrial_chemreactor.append({
	"Name": "Ethanol",
	"Input": items([
		["CarbonMonoxide", 250],
		["Hydrogen", 750]
	]),
	"Output": one_item("Ethanol", 1000),
	"Ticks" : 100
})

recipes_industrial_chemreactor.append({
	"Name": "NitricAcid",
	"Input": items([
		["Oxygen", 250],
		["Ammonia", 750]
	]),
	"Output": one_item("NitricAcid", 1000),
	"Ticks" : 150,
	"Colors": [[0.5,0.2,0.5,0.3],[0.0,0.5,0.25,0.3]]
})

recipes_industrial_chemreactor.append({
	"Name": "PlatinumSolution",
	"Input": items([
		["PyroplatiteDust", 10],
		["NitricAcid", 1000]
	]),
	"Output": one_item("PlatinumSolution", 1000),
	"Ticks" : 800,
	"Colors": [[0.0,0.5,0.25,0.3],[0.9,0.5,0.25,0.3]],
	"Tier": 5,
})

recipes_industrial_chemreactor.append({
	"Name": "Platinum",
	"Input": items([
		["PlatinumSolution", 1300],
		["AmmoniumChloride"]
	]),
	"Output": items([
		["PlatinumDust"]
	]),
	"Ticks" : 400,
	"Tier": 5,
	"Colors": [[0.0,0.5,0.25,0.3],[0.9,0.5,0.25,0.3]]
})

recipes_industrial_chemreactor.append({
	"Name": "HighCetaneDiesel",
	"Input": items([
		["Diesel", 900],
		["NitricAcid", 100],
	]),
	"Output": one_item("HighCetaneDiesel", 1000),
	"Ticks" : 1500,
	"Colors": [[0.4,0.4,0.0,0.15],[0.4,0.2,0.0,0.15]],
	"Tier": 5
})

recipes_industrial_chemreactor.append({
	"Name": "NitroBriquette",
	"Input": items([
		["FuelBriquette", 4],
		["NitricAcid", 250],
	]),
	"Output": one_item("NitroBriquette", 4),
	"Ticks" : 200,
	"Tier": 4,
})

recipes_industrial_chemreactor.append({
	"Name": "Superfuel",
	"Input": items([
		["HighCetaneDiesel", 1000],
		["Catalyst", 1, 0],
	]),
	"Output": one_item("Superfuel", 1000),
	"Ticks" : 1300,
	"Colors": [[0.4,0.2,0.0,0.15],[0.7,0.6,0.25,0.15]],
	"Tier": 5
})

recipes_industrial_chemreactor.append({
	"Name": "Superfuel2",
	"Input": items([
		["HighCetaneDiesel", 1000],
		["UltimateCatalyst", 1, 0],
	]),
	"Output": one_item("Superfuel", 1000),
	"Ticks" : 65,
	"Colors": [[0.4,0.2,0.0,0.15],[0.7,0.6,0.25,0.15]],
	"Tier": 7
})

recipes_chemical_bath.append({
	"Name":"RareEarthSludge",
	"Input": items([
		["RareEarthSludge", 1],
		["Ammonia", 300],
	]),
	"Output": one_item("YttriumDust", 2),
	"Tier":4,
	"Ticks" : 200,
	"Colors": [[0.8,0.8,0.1,0.3],[0.7,0.2,0.7,0.8]]
})

recipes_industrial_chemreactor.append({
	"Name": "CarbonPrecursor",
	"Input": items([
		["HeavyOil", 1000],
		["SulfuricAcid", 100]
	]),
	"Output": one_item("CarbonPrecursor", 1000),
	"Ticks" : 200,
	"Tier": 5,
})

recipes_pyro.append({
	"Name": "CarbonFiber",
	"Input": one_item("CarbonPrecursor", 500),
	"Output": one_item("CarbonFiber"),
	"Ticks" : 200,
	"Tier": 5,
})

append_recipe_hand({
	"Name": "CarbonFiberSheet",
	"Input": one_item("CarbonFiber", 2),
	"Output": one_item("CarbonFiberSheet"),
	"Ticks" : 200,
	"Tier": 5,
})

append_recipe_hand({
	"Name": "BuildingMaterial",
	"Input": one_item("RockOrSoil"),
	"Output": one_item("BuildingMaterial"),
	"Ticks" : 60
})

COMBUSTION_FUEL_DRAIN = 32000 / 32

for fuel in ["Superfuel", "Gasoline", "Diesel", "HighCetaneDiesel"]:
	material = named_material(fuel)
	recipes_combustion.append({
		"Name": fuel,
		"Input": one_item(fuel, 1000),
		"Output": no_items(),
		"Ticks": fuel_burn_time(material, COMBUSTION_FUEL_DRAIN)
	})

objects_array.append({ "Class": r_dict,
	"Name": "BlastFurnace" + r_dict,
	"Recipes": recipes_blast_furnace,
})

objects_array.append({ "Class": r_dict,
	"Name": "Oven" + r_dict,
	"Recipes": recipes_oven
})

objects_array.append({ "Class": r_dict,
	"Name": "Smelter" + r_dict,
	"Recipes": recipes_smelter
})

objects_array.append({ "Class": r_dict,
	"Name": "Macerator" + r_dict,
	"Recipes": recipes_macerator,
})

objects_array.append({ "Class": r_dict,
	"Name": "Boiler" + r_dict,
	"Recipes": recipes_boiler
})

energy_converters = ["StirlingEngine", "SteamEngine", "Generator", "IndustrialGenerator", "CompactGenerator", "ElectricEngine", "SteamTurbine", "IndustrialSteamTurbine", "Riteg", "ElectricFurnace", "KineticHeater", "SolarPanel", "SmallSolarPanel", "WindTurbine"]

for machine in machines:
	if machine["Name"] in energy_converters:
		objects_array.append({ "Class": r_dict,
			"Name": machine["Name"] + r_dict,
			"Recipes": [{
				"Name": "Generating",
				"Input": no_items(),
				"Output": no_items(),
				"Icon": machine["Energy"]["production_item"],
				"Ticks" : 200,
			}]
		})

objects_array.append({ "Class": r_dict,
	"Name": "Pump" + r_dict,
	"Recipes": recipes_pump
})

objects_array.append({ "Class": r_dict,
	"Name": "Separator" + r_dict,
	"Recipes": recipes_sep,
})

objects_array.append({ "Class": r_dict,
	"Name": "ArcSmelter" + r_dict,
	"Recipes": recipes_arc_furnace,
})

objects_array.append({ "Class": r_dict,
	"Name": "Electrolyzer" + r_dict,
	"Recipes": recipes_electrolyzer,
})

objects_array.append({ "Class": r_dict,
	"Name": "CuttingMachine" + r_dict,
	"Recipes": recipes_cutter
})

objects_array.append({ "Class": r_dict,
	"Name": "Fermenter" + r_dict,
	"Recipes": recipes_ferm,
})

objects_array.append({ "Class": r_dict,
	"Name": "MultitoolRobotArm" + r_dict,
	"Recipes": recipes_toolarm
})

objects_array.append({ "Class": r_dict,
	"Name": "AutomaticHammer" + r_dict,
	"Recipes": recipes_hammer,
})

objects_array.append({ "Class": r_dict,
	"Name": "Mixer" + r_dict,
	"Recipes": recipes_mixer
})

objects_array.append({ "Class": r_dict,
	"Name": "ChemReactor" + r_dict,
	"Recipes": recipes_chem,
})

objects_array.append({ "Class": r_dict,
	"Name": "InductionCoil" + r_dict,
	"Recipes": recipes_coil
})

objects_array.append({ "Class": r_dict,
	"Name": "IndustrialSmelter" + r_dict,
	"Recipes": recipes_indu,
})

objects_array.append({ "Class": r_dict,
	"Name": "HeatExchanger" + r_dict,
	"Recipes": recipes_exch
})

objects_array.append({ "Class": r_dict,
	"Name": "InverseHeatExchanger" + r_dict,
	"Recipes": recipes_iexch
})

objects_array.append({ "Class": r_dict,
	"Name": "CombustionEngine" + r_dict,
	"Recipes": recipes_combustion
})

objects_array.append({ "Class": r_dict,
	"Name": "PyrolysisUnit" + r_dict,
	"Recipes": recipes_pyro
})

objects_array.append({ "Class": r_dict,
	"Name": "FissionReactor" + r_dict,
	"Recipes": recipes_fission
})

objects_array.append({ "Class": r_dict,
	"Name": "AutomaticFarm" + r_dict,
	"Recipes": recipes_farm
})

objects_array.append({ "Class": r_dict,
	"Name": "AtmosphericCondenser" + r_dict,
	"Recipes": recipes_condens
})

objects_array.append({ "Class": r_dict,
	"Name": assembler_r_dict,
	"Recipes": recipes_assembler,
})

objects_array.append({ "Class": r_dict,
	"Name": "IndustrialChemReactor" + r_dict,
	"Recipes": recipes_industrial_chemreactor,
})

objects_array.append({ "Class": r_dict,
	"Name": "RocketPadStage" + r_dict,
	"StartTier": 0,
	"UsedIn": [{"Item": "RocketPad", "Tier": 0}],
	"Recipes": [{
		"Name": "RocketPadStage" + str(stage),
		"Input": items(bill),
		"Output": no_items(),
		"Ticks": ticks,
	} for stage, (bill, ticks) in enumerate([
		([["TitaniumPlate", 60], ["TitaniumElectricEngine", 4]], 640),
		([["TitaniumPlate", 60], ["QuantumCircuit", 8]], 720),
		([["ReinforcedFrame", 20]], 720),
		([["CompositePlate", 30]], 960),
		([["RocketFuel", 75000], ["CopperWire", 1500], ["AluminiumPlate", 400], ["Processor", 100]], 640),
	])],
})

objects_array.append({ "Class": r_dict,
	"Name": "SatelliteAntennaStage" + r_dict,
	"StartTier": 0,
	"UsedIn": [{"Item": "SatelliteAntenna", "Tier": 0}],
	"Recipes": [{
		"Name": "SatelliteAntennaStage" + str(stage),
		"Input": items(bill),
		"Output": no_items(),
		"Ticks": 1,
	} for stage, bill in enumerate([
		[["SteelPlate", 30], ["BasicFrame", 6], ["BuildingMaterial", 200]],
		[["AluminiumPlate", 160], ["ReinforcedFrame", 4]],
		[["BasicCoil", 25], ["Capacitor", 150], ["Processor", 15]],
		[["AluminiumElectricEngine", 6], ["AluminiumParts", 60]],
	])],
})

objects_array.append({ "Class": r_dict,
	"Name": "Radio" + r_dict,
	"Recipes": [{
		"Name": "Radio",
		"Input": no_items(),
		"Output": no_items(),
		"Icon": "Electricity",
		"Ticks" : 200,
	}],
})

objects_array.append({ "Class": r_dict,
	"Name": "AntimatterCollector" + r_dict,
	"StartTier": 0,
	"UsedIn": [{"Item": "AntimatterCollector", "Tier": 0}],
	"Recipes": [{
		"Name": "AntimatterTrap",
		"Input": one_item("EmptyAntimatterTrap"),
		"Output": one_item("AntimatterTrap"),
		"Ticks": 2000,
		"OrbitalFlux": 20000,
		"EnergyProductionPercent": 0,
	}] + [{
		"Name": plate + "Annihilation",
		"Input": items([
			["AntimatterTrap", 1],
			[plate + "Plate", 2000],
		]),
		"Output": one_item("EmptyAntimatterTrap"),
		"Ticks": 2500,
		"EnergyProductionPercent": 1000,
	} for plate in ["Copper", "Steel", "Aluminium"]],
})

objects_array.append({ "Class": r_dict,
	"Name": "PortalStage" + r_dict,
	"StartTier": 0,
	"UsedIn": [{"Item": "Portal", "Tier": 0}],
	"Recipes": [{
		"Name": "PortalStage" + str(tier),
		"Input": items(stage),
		"Output": no_items(),
		"Ticks": 1,
	} for tier, stage in enumerate([
		[["BuildingMaterial", 300]],
		[["CopperPlate", 75], ["CopperWire", 225]],
		[["BasicFrame", 90]],
		[["Capacitor", 300], ["Processor", 100], ["AluminiumPlate", 180]],
		[["AdvancedCoil", 200], ["BasicCoil", 600], ["QuantumCore", 200], ["PolyethyleneSheet", 400]],
		[["PowerCoil", 130], ["TitaniumBatteryBox", 12], ["QuantumCircuit", 16], ["ModularFrame", 120]],
		[["PlatinumReflector", 40], ["CompositePlate", 230], ["QuantumBrain", 24], ["ModularFrame", 250], ["PowerCoil", 60]],
		[["NeutroniumPlate", 70], ["AntimatterTrap", 2], ["ModularFrame", 200], ["PowerCoil", 100]],
		[["ReinforcedFrame", 300], ["AluminiumPlate", 1000], ["PowerCoil", 40], ["NeutroniumPlate", 60]],
	])],
})

objects_array.append({ "Class": r_dict,
	"Name": "ChemicalBath" + r_dict,
	"Recipes": recipes_chemical_bath
})

objects_array.append({ "Class": r_dict,
	"Name": "FusionReactor" + r_dict,
	"Recipes": recipes_fusion_reactor
})

objects_array.append({ "Class": r_dict,
	"Name": "IndustrialBoiler" + r_dict,
	"Recipes": recipes_industrial_boiler
})

objects_array.append({ "Class": r_dict,
	"Name": "FractionatingColumn" + r_dict,
	"Recipes": oil_crack
})

objects_array.append({ "Class": r_dict,
	"Name": "Hand" + r_dict,
	"Recipes": recipes_hand,
})

data = {
	"Objects": objects_array
}

write_file("Generated/Recipes/misc.json", data)