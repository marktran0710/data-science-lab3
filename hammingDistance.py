import math
def hammingDistance(x_coord, y_coord):
	temp = []
	for i, j in zip(x_coord, y_coord):
		temp.append(i-j)
	return math.sqrt((temp[0]**2) + (temp[1]**2))