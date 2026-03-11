def efficiency_report(water_used,water_saved):

    total=water_used+water_saved

    efficiency=(water_saved/total)*100

    return round(efficiency,2)