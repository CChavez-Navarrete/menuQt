from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic

from clases_load.load_dialogo import Dialogo
from clases_load.load_dialogo_suma import DialogoSuma 

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/menu_principal.ui", self)
        self.actionSaludo.triggered.connect(self.dialogoSaludo)
        self.actionCalculadora .triggered.connect(self.dialogoSuma)
        self.Ejercicio1.triggered.connect(self.CalcualrRecta)
        self.Ejercicio2.triggered.connect(self.Calcular_cordenadas)
        self.actionSalir.triggered.connect(self.close)
        
    def dialogoSaludo(self):
        dialogo = Dialogo()
        dialogo.exec_()
        
    def dialogoSuma(self):
        dialogo = DialogoSuma()
        dialogo.exec_()
        
    def CalcualrRecta(self):
        dialogo = DialogoSuma()
        dialogo.exec_()
    
    def Calcular_cordenadas(self):
        dialogo = DialogoSuma()
        dialogo.exec_()