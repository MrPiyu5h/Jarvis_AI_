from gui.gui_main import JarvisGUI
from PyQt5.QtWidgets import QApplication

if __name__=="__main__":
    import sys
    app=QApplication(sys.argv)
    window=JarvisGUI()
    window.show()
    sys.exit(app.exec_())
