class Television: # {
	"""Represents a television with power, channel, mute, and volume controls."""

	MIN_VOLUME = 0
	MAX_VOLUME = 26
	MIN_CHANNEL = 0
	MAX_CHANNEL = 9

	def __init__(self) -> None: # {
		"""Initialize the television with default settings."""
		self.__status = False
		self.__muted = False
		self.__volume = Television.MAX_VOLUME // 2
		self.__channel = Television.MIN_CHANNEL

	def power(self) -> None: # {
		"""Toggle the television's power state."""
		self.__status = not self.__status

	def mute(self) -> None: # {
		"""Toggle mute if the television is powered on."""
		if (not self.__status): # {
			return
		# }
		self.__muted = not self.__muted

	def isMuted(self) -> bool:
		"""Tells external program if it's muted"""
		return self.__muted;

	def channel_up(self) -> None: # {
		"""Increase the channel, wrapping to the minimum if necessary."""
		if (not self.__status): # {
			return
		# }
		if (self.__channel + 1 > Television.MAX_CHANNEL): # {
			self.__channel = Television.MIN_CHANNEL
		else:
			self.__channel += 1

	def channel_down(self) -> None: # {
		"""Decrease the channel, wrapping to the maximum if necessary."""
		if (not self.__status): # {
			return
		# }
		if (self.__channel - 1 < Television.MIN_CHANNEL): # {
			self.__channel = Television.MAX_CHANNEL
		else:
			self.__channel -= 1

	def set_channel(self, num: int) -> None: # {
		"""Set the channel if the television is on and the channel is valid."""
		if (not self.__status): # {
			return
		# }
		if (Television.MIN_CHANNEL <= num <= Television.MAX_CHANNEL): # {
			self.__channel = num

	def is_on(self) -> bool: # {
		"""Return whether the television is powered on."""
		return self.__status
	# }

	def volume_up(self) -> None: # {
		"""Increase the volume if the television is on and below maximum."""
		if (not self.__status): # {
			return
		self.__muted = False
		if (self.__volume + 1 > Television.MAX_VOLUME): # {
			return
		# }
		else:
			self.__volume += 1

	def volume_down(self) -> None: # {
		"""Decrease the volume if the television is on and above minimum."""
		if (not self.__status): # {
			return
		self.__muted = False
		if (self.__volume - 1 < Television.MIN_VOLUME): # {
			return
		# }
		else:
			self.__volume -= 1

	def __getVol(self) -> int:
		"""Return the effective volume, accounting for mute."""
		if (self.__muted): # {
			return 0
		# }
		else:
			return self.__volume
	# }

	def getChannel(self) -> int: # {
		"""Return the current channel."""
		return self.__channel
	# }

	def getVolume(self) -> int: # {
		"""Return the current effective volume."""
		return self.__getVol()

	def __str__(self) -> str: # {
		"""Return a string describing the television's current state."""
		return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__getVol()}"