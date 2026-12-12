pasta = ("pasta arrabiata", "italaian", 20, "medium")
biryani = ("chicken biryani", "indian", 45, "hard")
print("recepie 1:", pasta)
print("name:", pasta[0])
print("cuisine:", pasta[1])
print("difficulty:", pasta[-1])

all_recepies = (pasta,biryani)
print("\nFirst recepie name:", all_recepies[0][0])
print("second recepie time:", all_recepies[1][2], "mins")
print("pasta details(sliced):", pasta[1:3])

print("\nPasta recepie details:")
for detail in pasta:
    print(" -", detail)

pasta_ingredients = {"tomato", "garlic", "olive oil", "chilli", "pasta", "garlic"}
biryani_ingredients = {"rice", "chicken", "garlic", "onion", "tomato", "spices"}
print("\nPasta ingredients:", pasta_ingredients)
print("biryani ingredients:", biryani_ingredients)
print("total pasta ingredients:", len(pasta_ingredients))

pasta_ingredients.add("parmesan")
pasta_ingredients.discard("chilli")
print("\nUpdated pasta ingredients:", pasta_ingredients)

all_ingredients = pasta_ingredients.union(biryani_ingredients)
common= pasta_ingredients.intersection(biryani_ingredients)
only_pasta = pasta_ingredients.difference(biryani_ingredients)
unique_to_eachother= pasta_ingredients.symmetric_difference(biryani_ingredients)

print("\nall ingredients(union):", all_ingredients)
print("common ingredients(intersection):", common)
print("only in pasta (difference):", only_pasta)
print("not shared(symm.difference):", unique_to_eachother)