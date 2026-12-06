import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from core.logger import logger

if __name__ == "__main__":
    logger.info("Starting Maitu AI...")
    app = QApplication(sys.argv)
    
    window = MainWindow()
    window.show()
    
    try:
        sys.exit(app.exec())
    except KeyboardInterrupt:
        logger.info("App closed manually via terminal.")
        sys.exit(0)