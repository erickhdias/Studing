people = {
    "Larissa": "31-99022-6789",
    "Thaigo": "31-98762-9020",
    "Matheus": "31-92345-7889"

}

name = input("Name: ")

if name in people:
    number = people[name]
    print(f"Found: {name}: {number}")
else:
    print("Not Found")