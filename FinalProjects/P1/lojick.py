import os

os.environ["QT_FFMPEG_DEBUG"] = "0"
os.environ["QT_LOGGING_RULES"] = "qt.multimedia.*=false"

from PyQt6.QtCore import QUrl
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget
from PyQt6.QtWidgets import QMainWindow
from FinalProjects.P1.ghouuhey import Ui_MainWindow
from FinalProjects.P1.television import Television


class Lojick(QMainWindow, Ui_MainWindow): # {
	"""Provides the graphical interface and media playback for the television"""

	def __init__(self) -> None:
		"""Initialize the interface, media player, and button connections"""
		super().__init__()
		self.setupUi(self)

		# Media Player
		self.videoWidget = QVideoWidget(self.viewScreen)
		self.videoWidget.setGeometry(self.viewScreen.rect())
		self.videoWidget.show()

		self.mediaPlayer = QMediaPlayer(self)
		self.audioOutput = QAudioOutput(self)

		self.mediaPlayer.setVideoOutput(self.videoWidget)
		self.mediaPlayer.setAudioOutput(self.audioOutput)

		self.audioOutput.setVolume(0.5)

		# Number Buttons
		self.button0.clicked.connect(self.number0)
		self.button1.clicked.connect(self.number1)
		self.button2.clicked.connect(self.number2)
		self.button3.clicked.connect(self.number3)
		self.button4.clicked.connect(self.number4)
		self.button5.clicked.connect(self.number5)
		self.button6.clicked.connect(self.number6)
		self.button7.clicked.connect(self.number7)
		self.button8.clicked.connect(self.number8)
		self.button9.clicked.connect(self.number9)

		# Control Buttons
		self.channelUp.clicked.connect(self.channel_up)
		self.channelDown.clicked.connect(self.channel_down)
		self.volumeUp.clicked.connect(self.volume_up)
		self.volumeDown.clicked.connect(self.volume_down)
		self.powerButton.clicked.connect(self.power)
		self.buttonMute.clicked.connect(self.mute)

		self.tv = Television()

	def number0(self) -> None:
		"""Switch to channel zero and play its video"""
		self.tv.set_channel(0)
		self.playChannel()

	def number1(self) -> None:
		"""Switch to channel one and play its video"""
		self.tv.set_channel(1)
		self.playChannel()

	def number2(self) -> None:
		"""Switch to channel two and play its video"""
		self.tv.set_channel(2)
		self.playChannel()

	def number3(self) -> None:
		"""Switch to channel three and play its video"""
		self.tv.set_channel(3)
		self.playChannel()

	def number4(self) -> None:
		"""Switch to channel four and play its video"""
		self.tv.set_channel(4)
		self.playChannel()

	def number5(self) -> None:
		"""Switch to channel five and play its video"""
		self.tv.set_channel(5)
		self.playChannel()

	def number6(self) -> None:
		"""Switch to channel six and play its video"""
		self.tv.set_channel(6)
		self.playChannel()

	def number7(self) -> None:
		"""Switch to channel seven and play its video"""
		self.tv.set_channel(7)
		self.playChannel()

	def number8(self) -> None:
		"""Switch to channel eight and play its video"""
		self.tv.set_channel(8)
		self.playChannel()

	def number9(self) -> None:
		"""Switch to channel nine and play its video"""
		self.tv.set_channel(9)
		self.playChannel()

	def mute(self):
		self.tv.mute()
		self.__updateVolume()

	def channel_up(self) -> None:
		"""Increase the channel and update video playback"""
		self.tv.channel_up()
		self.playChannel()

	def channel_down(self) -> None:
		"""Decrease the channel and update video playback"""
		self.tv.channel_down()
		self.playChannel()

	def volume_up(self) -> None:
		"""Increase the television volume and update audio output"""
		self.tv.volume_up()
		self.__updateVolume()

	def volume_down(self) -> None:
		"""Decrease the television volume and update audio output"""
		self.tv.volume_down()
		self.__updateVolume()

	def __updateVolume(self) -> None:
		"""Synchronize the media player's volume with the television"""
		self.audioOutput.setVolume(
			0.0 if self.tv.isMuted() else (self.tv.getVolume() / Television.MAX_VOLUME)
		)

	def power(self) -> None:
		"""Toggle television power and update video playback"""
		self.tv.power()
		self.playChannel()
	# }

	def genWidth(self) -> int: # {
		"""Return the window's current width"""
		return self.width()
	# }

	def genHeight(self) -> int:
		"""Return the window's current height"""
		return self.height()
	# }

	def playChannel(self) -> None:
		"""Play the video associated with the current channel"""
		if (not self.tv.is_on()):
			self.mediaPlayer.stop()
			return

		link = os.path.dirname(__file__) + os.sep + "videos" + os.sep

		match self.tv.getChannel():
			case 0:
				link += "eggman.mp4"
			case 1:
				link += "hey.mp4"
			case 2:
				link += "muffintime.mp4"
			case 3:
				link += "splode.mp4"
			case 4:
				link += "kg.mp4"
			case 5:
				link += "tm.mp4"
			case 6:
				link += "nt.mp4"
			case 7:
				link += "gc.mp4"
			case 8:
				link += "mbt.mp4"
			case 9:
				link += "corn.mp4"
			case _:
				link = ""

		if (not link or not os.path.isfile(link)):
			self.mediaPlayer.stop()
			return

		self.mediaPlayer.stop()
		self.mediaPlayer.setSource(QUrl.fromLocalFile(link))
		self.mediaPlayer.play()
# }