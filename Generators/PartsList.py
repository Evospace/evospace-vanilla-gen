## -*- coding: utf-8 -*-

from Common import *
from Materials import *

parts = [
	{
		"Label": "Parts",
		"Name": "Parts",
		"StackSize": 64,
		"Meshes":["/Game/Models/PartsCrate"],
		"Materials":["/Game/Materials/Pine","/Game/Materials/%Material%"],
	},{
		"Label": "Solar Cell",
		"Name": "SolarCell",
		"StackSize": 32,
		"Meshes": ["/Game/Models/ingot"],
		"Materials": ["", "/Game/CoreContent/solar"]
	},{
		"Label": "Alternator",
		"Name": "Alternator",
		"Composed": True,
		"StackSize": 16,
		"Meshes":["/Game/Models/PartsCrate"],
		"Materials":["/Game/Materials/Copper","/Game/Materials/%Material%"],
	},{
		"Label": "Sheet",
		"Name": "Sheet",
		"StackSize": 128
	},{
		"Label": "Wire",
		"Name": "Wire",
		"StackSize": 128
	},{
		"Label": "Foil",
		"Name": "Foil",
		"StackSize": 128
	}
]

def named_part(name):
	list = [x for x in parts if x["Name"] == name]
	if len(list) > 0:
		return list[0]
	raise Exception(f"Part {name} not found!")

circuits = [
	"CopperParts",
	"CopperParts",
	"Circuit",
	"AdvancedCircuit",
	"Processor",
	"QuantumCircuit",
	"QuantumProcessor",
	"QuantumBrain",
]

catalyzers = [
	"CopperDust",      # 0 stone
	"CopperDust",      # 1 copper
	"GoldDust",        # 2 steel
	"GoldDust",        # 3 alum
	"Processor",        # 4 ss
	"QuantumCircuit",   # 5 tita
	"QuantumProcessor", # 6 hard
	"QuantumBrain",     # 7 neu
]

a_wires = [
	["CopperWire", 1], # 0 stone
	["CopperWire", 1.5], # 1 copper
	["CopperWire", 2], # 2 steel
	["CopperWire", 2.5], # 3 alum
	["CopperWire", 3],   # 4 ss
	["GoldWire", 1], # 5 tita
	["PlatinumWire", 1],  # 6 hard
	["YttriumWire", 1],  # 7 neu
]

cables = [
	"CopperConnector",
	"CopperConnector",
	"CopperConnector",
	"CopperConnector",
	"CopperConnector",
	"CopperConnector",
	"CopperConnector",
	"CopperConnector",
]

tools = [
	{
		"Name": "Multitool",
		"Label": "Multitool",
		"ItemLogic": "/Game/Equipped/MultitoolBP.MultitoolBP_C",
		"CommonTextKeys": [
			"Multitool"
		]
	},{
		"Name": "Screwdriver",
		"Label": "Screwdriver",
		"ItemLogic": "/Game/Equipped/ScrewdriverBP.ScrewdriverBP_C",
		"CommonTextKeys": [
			"Screwdriver"
		]
	},{
		"Name": "PaintTool",
		"Label": "Paint Tool",
		"ItemLogic": "PaintToolItemLogic",
	},{
		"Name": "ConstructionTool",
		"Label": "Blueprint Tool",
		"ItemLogic": "/Game/Equipped/ConstructionToolBP.ConstructionToolBP_C",
	},{
		"Name": "DeconstructionTool",
		"Label": "Deconstruction Tool",
		"ItemLogic": "DeconstructionTool",
	},{
		"Name": "UpgradeTool",
		"Label": "Upgrade Tool",
		"ItemLogic": "UpgradeTool",
	},{
		"Name": "ConstructionBlueprint",
		"Label": "Construction Blueprint",
        "ItemLogic": "/Game/Equipped/BlueprintToolBP.BlueprintToolBP_C",
	},{
		"Name": "CargoWagon",
		"Label": "Cargo Wagon",
		"ItemLogic": "TrainPlacerItemLogic",
		"Image": "T_CargoWagon",
		"Category": "Vehicles",
	},{
		"Name": "TankWagon",
		"Label": "Tank Wagon",
		"ItemLogic": "TrainPlacerItemLogic",
		"Image": "T_TankWagon",
		"Category": "Vehicles",
	},{
		"Name": "Locomotive",
		"Label": "Locomotive",
		"ItemLogic": "TrainPlacerItemLogic",
		"Image": "T_Locomotive",
		"Category": "Vehicles",
	},{
		"Name": "GroundLevelingTool",
		"Label": "Ground Leveling Tool",
		"ItemLogic": "/Game/Equipped/GroundLevelingToolBP.GroundLevelingToolBP_C",
	},{
		"Name": "GhostReplacerTool",
		"Label": "Ghost Replacer Tool",
		"ItemLogic": "GhostReplacerToolItemLogic",
		"Image": "T_LinkTool",
	},{
		"Name": "OffroadVehicle",
		"Label": "Offroad Vehicle",
		"ItemLogic": "VehicleItemLogic",
		"Image": "T_OffroadVehicle",
		"Category": "Vehicles",
	},{
		"Name": "Boat",
		"Label": "Boat",
		"ItemLogic": "/Game/Equipped/BoatItemBP.BoatItemBP_C",
		"Image": "T_Boat",
		"Category": "Vehicles",
	},{
		"Name": "Crawler",
		"Label": "Crawler",
		"ItemLogic": "/Game/Equipped/CrawlerItemBP.CrawlerItemBP_C",
		"Image": "T_Crawler",
		"Category": "Vehicles",
	},{
		"Name": "Drone",
		"Label": "Drone",
		"ItemLogic": "DroneItemLogic",
		"Image": "T_Drone",
		"Category": "Vehicles",
		"StackSize": 8,
	}
	#{
	#	"Name": "BuildTool",
	#	"Label": "Build Tool",
	#	"ItemLogic": "/Game/Equipped/BuildToolBP.BuildToolBP_C",
	#	"StartTier": 7,
	#	"EndTier": 7,
	#}
	#,{
	#	"Name": "AdminTool",
	#	"Label": "Admin Tool",
	#	"ItemLogic": "/Game/Equipped/AdminToolBP.AdminToolBP_C",
	#	"StartTier": 7,
	#	"EndTier": 7,
	#},
	#{
	#	"Name": "StorageUpgrade",
	#	"Label": "Storage Upgrade",
	#	"ItemLogic": "/Game/Equipped/StorageUpgradeBP.StorageUpgradeBP_C",
	#	"StartTier": 0,
	#	"EndTier": 7,
	#}
]