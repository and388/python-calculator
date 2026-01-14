import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton

app = QApplication(sys.argv)
window = QMainWindow()
central_widget = QWidget()
layout = QVBoxLayout()

def slot_exemplo ():
    print('this slot_exemplo was executed')

central_widget.setLayout(layout)
window.setCentralWidget(central_widget)

botao = QPushButton("texto do botão 1")
botao.setStyleSheet('color:blue; background-color:white; margin-inline: 30px')

botao2 = QPushButton("clique no botão 2")
botao2.setStyleSheet('color:red ; background-color:white; margin-inline: 30px; font-weight: 300')

layout.addWidget(botao)
layout.addWidget(botao2)

botao2 =QPushButton('Esse é o Botão 2')
status_bar = window.statusBar()
status_bar.showMessage("this is my statusBar")

menu = window.menuBar()
menu_bar = menu.addMenu('My first menu bar')
#stylesheet não funciona aqui 
#menu_bar.setStyleSheet('background_color:red; color: white;')
menu_action = menu_bar.addAction('This is my first action')
menu_action.triggered.connect(slot_exemplo)


window.show()
app.exec()

