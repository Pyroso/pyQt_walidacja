import sys

from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QDialog, QApplication, QMessageBox

from layout import Ui_Dialog


class MyForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.show()
        self.ui.photo1Label.setPixmap(QPixmap("000-zdjecie.jpg"))
        self.ui.photo2Label.setPixmap(QPixmap("000-odcisk.jpg"))
        self.ui.confirmButton.clicked.connect(self.confirm)
        self.ui.numberEdit.editingFinished.connect(self.photoLabel)

    def photoLabel(self):
        if self.ui.numberEdit.text() == "000":
            self.ui.photo1Label.setPixmap(QPixmap("000-zdjecie.jpg"))
            self.ui.photo2Label.setPixmap(QPixmap("000-odcisk.jpg"))
        elif self.ui.numberEdit.text() == "111":
            self.ui.photo1Label.setPixmap(QPixmap("111-zdjecie.jpg"))
            self.ui.photo2Label.setPixmap(QPixmap("111-odcisk.jpg"))
        elif self.ui.numberEdit.text() == "333":
            self.ui.photo1Label.setPixmap(QPixmap("333-zdjecie.jpg"))
            self.ui.photo2Label.setPixmap(QPixmap("333-odcisk.jpg"))
        else:
            self.ui.photo1Label.setPixmap(QPixmap(""))
            self.ui.photo2Label.setPixmap(QPixmap(""))

    def confirm(self):
        wybor = ""
        if self.ui.blueButton.isChecked():
            wybor = "niebieskie"
        elif self.ui.greenButton.isChecked():
            wybor = "zielone"
        elif self.ui.beerButton.isChecked():
            wybor = "piwne"
        if self.ui.nameEdit.text() != "" and self.ui.surnameEdit.text() != "":
            QMessageBox.information(
                self,
                "Info",
                f"{self.ui.nameEdit.text()} {self.ui.surnameEdit.text()}, Kolor oczu {wybor}"
            )
        else:
            QMessageBox.information(self, "Info", "Wprowadź dane")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = MyForm()
    sys.exit(app.exec())