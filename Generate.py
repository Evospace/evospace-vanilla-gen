import importlib.util
import os
import sys

our_path = os.path.dirname(os.path.abspath(__file__))
generators_path = os.path.join(our_path, "Generators")

sys.path.insert(0, generators_path)

from Common import get_generated_files, flush_generated_files
from ValidateTiers import validate_generated
from ItemTiers import complete_item_tiers
from RecipeProductivity import mark_allow_productivity, module_machines_off_productivity

print(our_path)

def run_generator(file_path):
	rel_path = os.path.relpath(file_path, generators_path)
	module_name = "gen_" + rel_path.replace(os.sep, "_").replace(".", "_")
	spec = importlib.util.spec_from_file_location(module_name, file_path)
	module = importlib.util.module_from_spec(spec)
	sys.modules[module_name] = module
	spec.loader.exec_module(module)

generator_files = [
	"Achievements.py",
	"Biomes.py",
	"CoverItemsGen.py",
	"Covers.py",
	"DesignableBlocks.py",
	"HandRecipes.py",
	"LogicImport.py",
	"LogicExport.py",
	"MachinesGen.py",
	"MapgenCore.py",
	"MiscGen.py",
	"MiscRec.py",
	"Modifiers.py",
	"OresGen.py",
	"OresRec.py",
	"PartsGen.py",
	"Planets.py",
	"Props.py",
	"Radio.py",
	"Researches.py",
	"Experiments.py",
	"Spawn.py",
	"Speaker.py",
	"Weather.py",
]

for filename in generator_files:
	full_path = os.path.join(generators_path, filename)
	print(full_path + " is runned")
	run_generator(full_path)
	print("Done")

derived_count, untiered = complete_item_tiers(get_generated_files())
print(f"ItemTiers: {derived_count} derived, {len(untiered)} without tier")

productive_count, recipe_total = mark_allow_productivity(get_generated_files())
print(f"RecipeProductivity: {productive_count} of {recipe_total} recipes allow productivity")
module_problems = module_machines_off_productivity(get_generated_files())
for problem in module_problems:
	print("RecipeProductivity error: " + problem)
if module_problems:
	sys.exit(1)

dictionary_count, recipe_count, clamped_count, warnings = validate_generated(
	get_generated_files(),
	validate_tiers=True,
	validate_machine_recipes=True
)
print(f"ValidateTiers: ok ({dictionary_count} dictionary start tiers, {recipe_count} recipes, {clamped_count} clamped to their start tier)")
for warning in warnings:
	print(f"ValidateTiers warning: {warning}")

flush_generated_files()
