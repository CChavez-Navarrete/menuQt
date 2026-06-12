from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.calculadora import Calculadora


class DialogoSuma(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/dialogo_suma.ui", self)
        
        self.btn_sumar.clicked.connect(self.calcular_suma)
    
    def calcular_suma(self):
        casio = Calculadora()
        casio.numero1 = float(self.txt_numero1.text())
        casio.numero2 = float(self.txt_numero2.text())
        casio.calcularSuma()
        self.lbl_resultado.setText(f" {casio.suma}")
        