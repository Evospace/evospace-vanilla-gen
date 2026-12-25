from Common import *
from MachinesList import *
from MiscGen import *
import copy

objects_array = []

recipes_hand = []

recipes_press = []

def append_recipe_hand(recipe):
	item_count = 0
	for item in recipe["Input"]["Items"]:
		item_count = item_count + item["Count"]
	
	dec_recipe = copy.deepcopy(recipe)

	recipes_hand.append(recipe)
	
	output = copy.deepcopy(dec_recipe["Input"])
	
	dec_recipe["Ticks"] = 60
	dec_recipe["ResourceInput"] = { "Name": "Kinetic", "Count": 100 }
	recipes_press.append(dec_recipe)

recipes_hand.append({
	"Name": "Steampack",
	"Input":{
		"Items":[
			{
				"Name": "CopperParts",
				"Count": 6
			},
			{
				"Name": "CopperPlate",
				"Count": 2
			},
			{
				"Name": "CopperPipe",
				"Count": 4
			},
			{
				"Name": "Circuit",
				"Count": 10
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Steampack",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "AdvancedSteampack",
	"Input":{
		"Items":[
			{
				"Name": "StainlessSteelParts",
				"Count": 30
			},
			{
				"Name": "StainlessSteelPlate",
				"Count": 10
			},
			{
				"Name": "CopperPipe",
				"Count": 30
			},
			{
				"Name": "Processor",
				"Count": 10
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "AdvancedSteampack",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "HighCapacitySteampack",
	"Input":{
		"Items":[
			{
				"Name": "SteelParts",
				"Count": 30
			},
			{
				"Name": "SteelPlate",
				"Count": 10
			},
			{
				"Name": "CopperPipe",
				"Count": 5
			},
			{
				"Name": "Circuit",
				"Count": 15
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "HighCapacitySteampack",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "HighPressureSteampack",
	"Input":{
		"Items":[
			{
				"Name": "SteelParts",
				"Count": 6
			},
			{
				"Name": "SteelPlate",
				"Count": 2
			},
			{
				"Name": "CopperPipe",
				"Count": 30
			},
			{
				"Name": "Circuit",
				"Count": 15
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "HighPressureSteampack",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "Jetpack",
	"Input":{
		"Items":[
			{
				"Name": "AluminiumParts",
				"Count": 10
			},
			{
				"Name": "AluminiumPlate",
				"Count": 3
			},
			{
				"Name": "AluminiumPipe",
				"Count": 6
			},
			{
				"Name": "AdvancedCircuit",
				"Count": 10
			},
			{
				"Name": "AluminiumElectricEngine",
				"Count": 2
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Jetpack",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "AdvancedJetpack",
	"Input":{
		"Items":[
			{
				"Name": "StainlessSteelParts",
				"Count": 10
			},
			{
				"Name": "StainlessSteelPlate",
				"Count": 3
			},
			{
				"Name": "StainlessSteelPipe",
				"Count": 6
			},
			{
				"Name": "Processor",
				"Count": 10
			},
			{
				"Name": "StainlessSteelElectricEngine",
				"Count": 2
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "AdvancedJetpack",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "AntigravityUnit",
	"Input":{
		"Items":[
			{
				"Name": "CompositeParts",
				"Count": 20
			},
			{
				"Name": "CompositePlate",
				"Count": 2
			},
			{
				"Name": "CompositePipe",
				"Count": 6
			},
			{
				"Name": "QuantumProcessor",
				"Count": 10
			},
			{
				"Name": "Catalyst",
				"Count": 4
			},
			{
				"Name": "CompositeElectricEngine",
				"Count": 8
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "AntigravityUnit",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "Flashlight",
	"Input":{
		"Items":[
			{
				"Name": "SteelPipe",
				"Count": 1
			},
			{
				"Name": "SteelLamp",
				"Count": 1
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Flashlight",
				"Count": 1
			}
		]
	},
	"Ticks" : 20
})

recipes_hand.append({
	"Name": "NightVision",
	"Input":{
		"Items":[
			{
				"Name": "SteelParts",
				"Count": 32
			},
			{
				"Name": "Circuit",
				"Count": 16
			},
			{
				"Name": "Glass",
				"Count": 10
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "NightVision",
				"Count": 1
			}
		]
	},
	"Ticks" : 400
})

recipes_hand.append({
	"Name": "AdvancedNightVision",
	"Input":{
		"Items":[
			{
				"Name": "StainlessSteelParts",
				"Count": 64
			},
			{
				"Name": "Processor",
				"Count": 16
			},
			{
				"Name": "Glass",
				"Count": 10
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "AdvancedNightVision",
				"Count": 1
			}
		]
	},
	"Ticks" : 400
})

recipes_hand.append({
	"Name": "OffroadVehicle",
	"Input":{
		"Items":[
			{
				"Name": "SteelPlate",
				"Count": 40
			},
			{
				"Name": "SteelParts",
				"Count": 60
			},
			{
				"Name": "SteelPipe",
				"Count": 20
			},
			{
				"Name": "SteelElectricEngine",
				"Count": 4
			},
			{
				"Name": "BasicFrame",
				"Count": 8
			},
			{
				"Name": "Circuit",
				"Count": 20
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "OffroadVehicle",
				"Count": 1
			}
		]
	},
	"Ticks" : 600
})

recipes_hand.append({
	"Name": "Crawler",
	"Input":{
		"Items":[
			{
				"Name": "StainlessSteelPlate",
				"Count": 80
			},
			{
				"Name": "StainlessSteelParts",
				"Count": 60
			},
			{
				"Name": "StainlessSteelPipe",
				"Count": 20
			},
			{
				"Name": "StainlessSteelElectricEngine",
				"Count": 6
			},
			{
				"Name": "ModularFrame",
				"Count": 12
			},
			{
				"Name": "Processor",
				"Count": 10
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Crawler",
				"Count": 1
			}
		]
	},
	"Ticks" : 900
})

recipes_hand.append({
	"Name": "Boat",
	"Input":{
		"Items":[
			{
				"Name": "SteelPlate",
				"Count": 30
			},
			{
				"Name": "SteelParts",
				"Count": 20
			},
			{
				"Name": "SteelElectricEngine",
				"Count": 1
			},
			{
				"Name": "BasicFrame",
				"Count": 4
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Boat",
				"Count": 1
			}
		]
	},
	"Ticks" : 400
})

recipes_hand.append({
	"Name": "CargoWagon",
	"Input":{
		"Items":[
			{
				"Name": "SteelPlate",
				"Count": 20
			},
			{
				"Name": "SteelParts",
				"Count": 10
			},
			{
				"Name": "BasicFrame",
				"Count": 2
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "CargoWagon",
				"Count": 1
			}
		]
	},
	"Ticks" : 200
})

recipes_hand.append({
	"Name": "TankWagon",
	"Input":{
		"Items":[
			{
				"Name": "SteelPlate",
				"Count": 30
			},
			{
				"Name": "SteelParts",
				"Count": 10
			},
			{
				"Name": "SteelPipe",
				"Count": 4
			},
			{
				"Name": "BasicFrame",
				"Count": 2
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "TankWagon",
				"Count": 1
			}
		]
	},
	"Ticks" : 200
})

recipes_hand.append({
	"Name": "Locomotive",
	"Input":{
		"Items":[
			{
				"Name": "SteelPlate",
				"Count": 30
			},
			{
				"Name": "SteelParts",
				"Count": 20
			},
			{
				"Name": "SteelPipe",
				"Count": 10
			},
			{
				"Name": "BasicFrame",
				"Count": 4
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Locomotive",
				"Count": 1
			}
		]
	},
	"Ticks" : 400
})

recipes_hand.append({
	"Name": "Drone",
	"Input":{
		"Items":[
			{
				"Name": "AluminiumPlate",
				"Count": 2
			},
			{
				"Name": "AluminiumElectricEngine",
				"Count": 1
			},
			{
				"Name": "Circuit",
				"Count": 1
			}
		]
	},
	"Output":{
		"Items":[
			{
				"Name": "Drone",
				"Count": 1
			}
		]
	},
	"Ticks" : 100
})

for r in recipes_hand:
	r["Locked"] = True

objects_array.append({ "Class": r_dict,
	"Name": "Hand" + r_dict,
	"Recipes": recipes_hand
})

data = {
	"Objects": objects_array
}

write_file("Generated/Recipes/misc_hand.json", data);