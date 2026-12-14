name = "Patrizio"
new_list = [letter for letter in name]
print(new_list)

range(1, 5)
new_range_list = [n * 2 for n in range(1, 5)]
print(new_range_list)

names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
short_names = [letters for letters in names if len(letters) < 5]
print(short_names)

names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
long_cap_names = [name.upper() for name in names if len(name) > 5]
print(long_cap_names)

