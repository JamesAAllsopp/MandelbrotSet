#from PyQt6.QtWidgets import QApplication, QLineEdit, QVBoxLayout, QWidget, QLabel
from PyQt6 import QtCore, QtGui, QtWidgets 
from PyQt6.QtCore import Qt
from mandelbrot_calculation.PyCalc import calculate 

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        self.width_dimension=400
        self.height_dimension=300
        super().__init__(parent)
        self.setWindowTitle("Mandelbrot set")
        self.resize(500,400)
        self.label = QtWidgets.QLabel()
        canvas = QtGui.QPixmap(self.width_dimension, self.height_dimension)
        canvas.fill(Qt.GlobalColor.white)
        self.label.setPixmap(canvas)
        #self.setCentralWidget(self.label)
        

        width = QtWidgets.QLineEdit(parent=self, text="X range")
        height = QtWidgets.QLineEdit(parent=self, text="Y range")
        vertical_layout = QtWidgets.QVBoxLayout()
        horizontal_layout = QtWidgets.QHBoxLayout()
        
        horizontal_layout.addWidget(height)
        horizontal_layout.addWidget(width)
        vertical_layout.addLayout(horizontal_layout)
        vertical_layout.addWidget(self.label)
        
        #self.setLayout(vertical_layout)
        self.draw_something()
        w = QtWidgets.QWidget()
        w.setLayout(vertical_layout)
        self.setCentralWidget(w)
        
    def draw_something(self):
        canvas = self.label.pixmap()
        painter = QtGui.QPainter(canvas)
        painter.drawLine(10, 10, 300, 200)
        pen = QtGui.QPen()
        pen.setColor(QtGui.QColor('red'))
        painter.setPen(pen)
        painter.drawPoint( 20, 20)
        painter.end()
        self.label.setPixmap(canvas)

app = QtWidgets.QApplication([])
window = MainWindow()
window.show()
app.exec()
