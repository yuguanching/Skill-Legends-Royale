import sys
from PyQt5 import QtWidgets
from Controller.MainPageController import MainPageController
from PyQt5.QtWidgets import *


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainPageController()
    window.show()
    sys.exit(app.exec_())