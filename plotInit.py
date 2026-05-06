import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import matplotlib.patches as patches
import numpy as np

nonFlyZone_2_x = [30, 60]
nonFlyZone_2_y = [40, 70]

def __buildWall(ax, user):
	con = ConnectionPatch([nonFlyZone_2_x[0], nonFlyZone_2_y[0]], [nonFlyZone_2_x[0], nonFlyZone_2_y[1]], 'data', 'data',
							arrowstyle="-", shrinkA=1, shrinkB=1,
							mutation_scale=20, fc="w")
	ax.add_artist(con)
	con = ConnectionPatch([nonFlyZone_2_x[1], nonFlyZone_2_y[0]], [nonFlyZone_2_x[1], nonFlyZone_2_y[1]], 'data', 'data',
							arrowstyle="-", shrinkA=1, shrinkB=1,
							mutation_scale=20, fc="w")
	ax.add_artist(con)
	con = ConnectionPatch([nonFlyZone_2_x[0], nonFlyZone_2_y[0]], [nonFlyZone_2_x[1], nonFlyZone_2_y[0]], 'data', 'data',
							arrowstyle="-", shrinkA=1, shrinkB=1,
							mutation_scale=20, fc="w")
	ax.add_artist(con)
	con = ConnectionPatch([nonFlyZone_2_x[0], nonFlyZone_2_y[1]], [nonFlyZone_2_x[1], nonFlyZone_2_y[1]], 'data', 'data',
							arrowstyle="-", shrinkA=1, shrinkB=1,
							mutation_scale=20, fc="w")
	ax.add_artist(con)

	rect=patches.Rectangle(
			(user[0]-10, user[1]-10),
			20,
			20,
			color='r',
			fill=False
			)
	ax.add_patch(rect)
	return ax


def plotInit(ue, uav, ue2=None):
	plt.ion()

	f, ax = plt.subplots(figsize=(6, 7))
	plt.xlim([-50, 120])
	plt.ylim([-50, 120])

	uePosition, = ax.plot(ue[0], ue[1], '-ro')
	ax = __buildWall(ax, ue)
	if ue2 is not None:
		ue2Position, = ax.plot(ue2[0], ue2[1], '-go')  # second target in green
		ax = __buildWall(ax, ue2)
	graph, = ax.plot(uav[0], uav[1], '-bo')
	plt.show()
	return f, graph