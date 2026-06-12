from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio2 import cordenadas


class Calcular_cordenadas(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/ejercicio2.ui", self)
        
        self.calcular.clicked.connect(self.calcular_distancia)
    
    def calcular_distancia(self):
        valor = cordenadas(0, 0, 0, 0)
        valor.x1 = float(self.valor1.text())
        valor.y1 = float(self.valor3.text())
        valor.x2 = float(self.valor2.text())
        valor.y2 = float(self.valor4.text())
        self.resultado.setText(f" d = {valor.calcular_distancia()}")
        