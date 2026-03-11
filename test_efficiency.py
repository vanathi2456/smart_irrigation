from src.analytics import efficiency_report

water_used = 20
water_saved = 10

efficiency = efficiency_report(water_used, water_saved)

print("Water Efficiency:", efficiency, "%")