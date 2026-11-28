class Television: # {
	MIN_VOLUME = 0
	MAX_VOLUME = 2
	MIN_CHANNEL = 0;
	MAX_CHANNEL = 9;

	def __init__(self):
		self.__status = False
		self.__muted = False
		self.__volume = Television.MIN_VOLUME
		self.__channel = Television.MIN_CHANNEL

	def power(self):
		self.__status = not self.__status;

	def mute(self):
		if (not self.__status): # {
			return
		# }
		self.__muted = not self.__muted

	def channel_up(self):
		if (not self.__status): # {
			return
		# }
		if (self.__channel + 1 > Television.MAX_CHANNEL): # {
			self.__channel = Television.MIN_CHANNEL
		else:
			self.__channel += 1

	def channel_down(self):
		if (not self.__status): # {
			return
		if (self.__channel - 1 < Television.MIN_CHANNEL): # {
			self.__channel = Television.MAX_CHANNEL
		else:
			self.__channel -= 1

	def volume_up(self):
		if (not self.__status): # {
			return
		self.__muted = False
		if (self.__volume + 1 > Television.MAX_VOLUME): # {
			return
		# }
		else:
			self.__volume += 1

	def volume_down(self):
		if (not self.__status): # {
			return;
		self.__muted = False
		if (self.__volume - 1 < Television.MIN_VOLUME): # {
			return
		# }
		else:
			self.__volume -= 1

	def __getVol(self):
		if (self.__muted): # {
			return 0
		# }
		else:
			return self.__volume
		# }
	def getChannel(self):
		return self.__channel
	# }
	def getVolume(self):
		return self.__getVol()

	def __str__(self): # {
		return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__getVol()}"