from PyQt6.QtCore import QUrl
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget
from PyQt6.QtWidgets import QMainWindow
from FinalProjects.P1.ghouuhey import Ui_MainWindow
from FinalProjects.P1.television import Television


class Lojick(QMainWindow, Ui_MainWindow): # {
	def __init__(self):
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

		self.tv = Television()

	def number0(self):
		pass

	def number1(self):
		pass

	def number2(self):
		pass

	def number3(self):
		pass

	def number4(self):
		pass

	def number5(self):
		pass

	def number6(self):
		pass

	def number7(self):
		pass

	def number8(self):
		pass

	def number9(self):
		pass

	def channel_up(self):
		pass

	def channel_down(self):
		pass

	def volume_up(self):
		pass

	def volume_down(self):
		pass

	def power(self):
		pass
	# }

	def genWidth(self): # {
		return self.width()
	# }
	def genHeight(self): # {
		return self.height()
	# }
	def playChannel(self):
		link = ""
		match(self.tv.getChannel()): # {
			case 1: # {
				link = ""
			case _: # {
				link = ""
		self.mediaPlayer.setSource(
			QUrl.fromLocalFile(link)
		)
		self.mediaPlayer.play()
# }