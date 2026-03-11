def distribute_water(zones,tank_water):

    total=sum(zones.values())

    result={}

    for zone,need in zones.items():

        result[zone]=(need/total)*tank_water

    return result