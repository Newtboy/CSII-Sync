from PyQt6.QtWidgets import QApplication

from lojick import *

def main() -> None: # {
	"""The actual do-er of this project"""
	app = QApplication([])
	window = Lojick()
	window.setFixedSize(window.genWidth(), window.genHeight())
	window.show()
	app.exec()
# }

if (__name__ == "__main__"): # {
	main()