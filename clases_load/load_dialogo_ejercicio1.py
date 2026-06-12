from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio1 import Recta


class CalcualrRecta(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/untitled.ui", self)
        
        self.calcular.clicked.connect(self.calcular_pendiente)
    
    def calcular_pendiente(self):
        valor = Recta(0, 0, 0, 0)
        valor.x1 = float(self.valor1.text())
        valor.y1 = float(self.valor3.text())
        valor.x2 = float(self.valor2.text())
        valor.y2 = float(self.valor4.text())
        self.resultado.setText(f" m = {valor.calcular_pendiente()}")
        