from PySide6.QtWidgets import QWidget, QApplication, QComboBox, QDateEdit, QPushButton, QTableWidget, QVBoxLayout, \
    QLabel, QTableWidgetItem

from oracle_db import obtener_estudiantes, obtener_tutores, crear_estancia, listar_estancias

class Ui_Main(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestor de Estancias")

        self.comboEstudiantes = QComboBox()
        for id_e, nombre in obtener_estudiantes():
            self.comboEstudiantes.addItem(nombre, id_e)

        self.comboTutores = QComboBox()
        for id_t, nombre in obtener_tutores():
            self.comboTutores.addItem(nombre, id_t)


        self.dateInicio = QDateEdit()
        self.dateFin = QDateEdit()

        self.btnCrear = QPushButton("Crear estancia")
        self.btnListar = QPushButton("Mostrar estancias")
        self.btnListar.clicked.connect(self.addEstancias)

        self.tabla = QTableWidget()
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels(
            ["ID", "Estudiante", "Tutor", "Inicio", "Fin"]
        )

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Estudiante:"))
        layout.addWidget(self.comboEstudiantes)

        layout.addWidget(QLabel("Tutores:"))
        layout.addWidget(self.comboTutores)

        layout.addWidget(QLabel("Fecha Inicio:"))
        layout.addWidget(self.dateInicio)

        layout.addWidget(QLabel("Fecha Fin:"))
        layout.addWidget(self.dateFin)

        layout.addWidget(self.btnCrear)
        layout.addWidget(self.btnListar)
        layout.addWidget(self.tabla)

        self.setLayout(layout)
        def addEstancias():
            data = listar_estancias()
            self.tabla.setRowCount(len(data))
            for row, fila in enumerate(data):
                for col, valor in enumerate(fila):
                    self.tabla.setItem(row, col, QTableWidgetItem(str(valor)))





if __name__ == "__main__":
    app = QApplication([])
    win = Ui_Main()
    win.show()
    app.exec()
