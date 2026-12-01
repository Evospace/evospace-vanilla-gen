from ItemTiers import iter_objects, item_names

BUILTIN_PRODUCTIVITY = {
	"AutomaticHammerRecipeDictionary",
	"OreWasherRecipeDictionary",
	"SifterRecipeDictionary",
	"SeparatorRecipeDictionary",
	"MaceratorRecipeDictionary",
	"ArcSmelterRecipeDictionary",
}

INTERMEDIATE_CATEGORIES = {"Parts", "Plate", "Dust", "Ore", "Chemical"}

GROUND_BACK_CATEGORIES = {"Parts", "Plate"}


def mark_allow_productivity(generated_files):
	objects = list(iter_objects(generated_files))
	category = {obj["Name"]: obj.get("Category") for obj in objects if obj.get("Class") == "StaticItem"}

	def intermediate(recipe):
		outputs = item_names(recipe.get("Output"))
		return bool(outputs) and all(category.get(name) in INTERMEDIATE_CATEGORIES for name in outputs)

	def grinds_back(recipe):
		inputs = item_names(recipe.get("Input"))
		outputs = item_names(recipe.get("Output"))
		return (bool(outputs) and all(category.get(name) == "Dust" for name in outputs)
			and any(category.get(name) in GROUND_BACK_CATEGORIES for name in inputs))

	producers = {}
	for obj in objects:
		if obj.get("Class") != "RecipeDictionary":
			continue
		for recipe in obj.get("Recipes") or []:
			if grinds_back(recipe):
				continue
			for name in item_names(recipe.get("Output")):
				producers.setdefault(name, []).append(recipe)

	def refills(recipe):
		outputs = set(item_names(recipe.get("Output")))
		return any(outputs & set(item_names(producer.get("Input")))
			for name in item_names(recipe.get("Input")) for producer in producers.get(name, []))

	marked = total = 0
	for obj in objects:
		if obj.get("Class") != "RecipeDictionary":
			continue
		builtin = obj["Name"] in BUILTIN_PRODUCTIVITY
		for recipe in obj.get("Recipes") or []:
			total += 1
			if "AllowProductivity" not in recipe and not grinds_back(recipe) and not refills(recipe) and (builtin or intermediate(recipe)):
				recipe["AllowProductivity"] = True
			if recipe.get("AllowProductivity"):
				marked += 1
	return marked, total


def module_machines_off_productivity(generated_files):
	objects = list(iter_objects(generated_files))
	productive = {}
	for obj in objects:
		if obj.get("Class") != "RecipeDictionary":
			continue
		name = obj["Name"]
		productive[name] = productive.get(name, False) or any(recipe.get("AllowProductivity") for recipe in obj.get("Recipes") or [])
	used_in = {}
	for obj in objects:
		if obj.get("Class") == "RecipeDictionary":
			for use in obj.get("UsedIn") or []:
				used_in[use["Item"]] = obj["Name"]
	problems = []
	for obj in objects:
		if obj.get("Class") != "StaticBlock" or obj["Name"] not in used_in:
			continue
		if obj.get("MaxModules", 0) > 0 and not productive.get(used_in[obj["Name"]], False):
			problems.append(f"{obj['Name']}: MaxModules {obj['MaxModules']}, {used_in[obj['Name']]} has no recipes that allow productivity")
	return problems
