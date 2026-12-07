from PyQt6.QtWidgets import QApplication
import sys
import qdarkstyle
from IdusControl import CAMERA
if __name__ == "__main__":       
    
    appli = QApplication(sys.argv) 
    
    appli.setStyleSheet(qdarkstyle.load_stylesheet(qt_api='pyqt6'))
    #pathVisu='C:/Users/UPX/Desktop/python/andorIdus/confCamera.ini'
    # e1 = CAMERA(cam='cam1',fft='off',meas='on',affLight=False,separate=False,multi=False)#,confpath=pathVisu)  
    # e1.show()
    e = CAMERA(cam='cam1',fft='off',meas='on',affLight=False,separate=False,multi=False)#,confpath=pathVisu)  
    e.show()
    
    appli.exec_()    