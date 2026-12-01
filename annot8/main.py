import sys

from core.logger import logger
from PySide6.QtWidgets import QApplication

from annot8.app.main_window import MainWindow


def main():

    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    window = MainWindow()
    window.show()
    logger.log("annot8 started", "N")
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
