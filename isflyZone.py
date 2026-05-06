nonFlyZone_2_x = [35, 60]
nonFlyZone_2_y = [40, 70]

areaRange_x = [-10, 100]
areaRange_y = [-10, 100]

def isflyZone(position):
	result = True
	if position[0]>=nonFlyZone_2_x[0] and position[0]<=nonFlyZone_2_x[1] and position[1]>=nonFlyZone_2_y[0] and position[1]<=nonFlyZone_2_y[1]:
		result = False
	return result


def isflyInArea(position):
	result = True
	if position[0]>=areaRange_x[1] or position[0]<=areaRange_x[0] or position[1]>=areaRange_y[1] or position[1]<=areaRange_y[0]:
		result = False
	else:
		result = True

	return result