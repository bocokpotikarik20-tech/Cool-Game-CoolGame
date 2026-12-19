inventory = [
    {"name": "Железные Перчатки", "prarity": "rare", "power": 12},
    {"name": "Топор Берсерка", "prarity": "mythic", "power": 64},
    {"name": "Два Джагера", "prarity": "epic", "power": 38},
    {"name": "Старый Кинжал", "prarity": "ultra_common", "power": 8},
    {"name": "Меч Гатса", "prarity": "legengary", "power": 92},
]

#
# item_names = []
# for item in inventory:
#     item_names.append(item["name"])
#
#
# special_powers = {}
# for item in inventory:
#     if item["prarity"] in ("rare", "mythic"):
#         special_powers[item["name"]] = item["power"]



item_names = [item["name"] for item in inventory]

special_powers = {item["name"]: item["power"]
                  for item in inventory
                  if item["prarity"] in ("rare", "mythic")
}

print("Все предмети:", ", ".join(item_names))
print("Редкие и Мифическая:", ", ".join(special_powers.keys()))
