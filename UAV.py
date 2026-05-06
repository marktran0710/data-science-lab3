from isflyZone import isflyInArea
import numpy as np

class UAV():
	def __init__(self):
		self._position = [10, 10]
		self._moveTime = 10 

	def fly(self, actionIndex):
		temp = np.copy(self._position)
		# y down
		if actionIndex == 0:
			temp[1] = self._position[1] - self._moveTime
		# x right
		elif actionIndex == 1:
			temp[0] = self._position[0] + self._moveTime
		# y up
		elif actionIndex == 2:
			temp[1] = self._position[1] + self._moveTime
		# x left
		elif actionIndex == 3:
			temp[0] = self._position[0] - self._moveTime
		# y down, x left
		elif actionIndex == 4:
			temp[1] = self._position[1] - self._moveTime
			temp[0] = self._position[0] - self._moveTime
		# y up, x right
		elif actionIndex == 5:
			temp[1] = self._position[1] + self._moveTime
			temp[0] = self._position[0] + self._moveTime
		# y up, x left
		elif actionIndex == 6:
			temp[1] = self._position[1] + self._moveTime
			temp[0] = self._position[0] - self._moveTime
		# y down, x right
		elif actionIndex == 7:
			temp[1] = self._position[1] - self._moveTime
			temp[0] = self._position[0] + self._moveTime

		if isflyInArea(temp) is True:
			self._position = np.copy(temp)


		return self._position


	@property
	def position(self):
		return self._position

	
	@position.setter
	def position(self, position):
		self._position = position

	def uavReset(self):
		self._position = [10, 10]







	