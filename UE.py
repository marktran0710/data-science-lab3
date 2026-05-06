class UE():
	def __init__(self, coordinate):
		self._position = coordinate


	@property
	def position(self):
		return self._position

	@position.setter
	def position(self, position):
		self._position = position
	