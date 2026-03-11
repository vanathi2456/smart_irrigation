from src.water_budget import distribute_water

zones = {
"ZoneA":30,
"ZoneB":20,
"ZoneC":10
}

tank_water = 60

result = distribute_water(zones, tank_water)

print("Water Distribution:", result)