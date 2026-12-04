#Assume this as a REL-HAK dataset
ingredients_properties = {
    "Ingredient A": {"Property A", "Property B"},
    "Ingredient N": {"Property A", "Property C"},
    "Ingredient X": {"Property B", "Property D"},
    "Ingredient Y": {"Property C", "Property D"},
}

def find_substitute_any_property_match(ingredient_to_replace):
    target_properties = ingredients_properties[ingredient_to_replace]
    possible_substitutes = {}
    for ingredient, properties in ingredients_properties.items():
        if ingredient != ingredient_to_replace and target_properties.intersection(properties):
            possible_substitutes[ingredient] = len(target_properties.intersection(properties))
    sorted_substitutes = sorted(possible_substitutes.items(), key=lambda x: x[1], reverse=True)
    if sorted_substitutes:
        return sorted_substitutes[0][0]
    else:
        return "No match found based on properties"

substitute = find_substitute_any_property_match("Ingredient A")
print(f"Substitute for Ingredient A based on any property match: {substitute}")
