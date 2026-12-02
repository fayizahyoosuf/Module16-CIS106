# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 11:08:08 2026

@author: shama
"""

from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
)


class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f"{first.lower()}.{last.lower()}@company.com"

    def fullname(self):
        return f"{self.first} {self.last}"

    def compute_bonus(self, rate):
        return rate * self.pay


class Manager(Employee):
    def long_term_bonus(self):
        return 0.40 * self.pay


HEADER = (
    f"{'Role':<9} {'Name':<18} {'Email':<25} {'Salary':>11} {'Bonus':>10} {'Long-Term':>11}\n"
    + "-" * 89
)


def calculate_bonus():
    role = role_box.currentText()
    first = first_input.text()
    last = last_input.text()
    pay = float(salary_input.text())
    rate = float(rate_input.text())

    if role == "Manager":
        emp = Manager(first, last, pay)
        lt_bonus = f"${emp.long_term_bonus():,.2f}"
    else:
        emp = Employee(first, last, pay)
        lt_bonus = "N/A"

    bonus = emp.compute_bonus(rate)
    row = f"{role:<9} {emp.fullname():<18} {emp.email:<25} ${emp.pay:>10,.2f} ${bonus:>9,.2f} {lt_bonus:>11}"

    current_text = result_label.text()
    result_label.setText(current_text + "\n" + row)

    first_input.clear()
    last_input.clear()
    salary_input.clear()
    first_input.setFocus()


app = QApplication.instance() or QApplication([])
window = QWidget()
window.setWindowTitle("Employee Bonus Calculator")
window.resize(780, 400)

role_label = QLabel("Select Role:")
role_box = QComboBox()
role_box.addItems(["Employee", "Manager"])

first_label = QLabel("First Name:")
first_input = QLineEdit()

last_label = QLabel("Last Name:")
last_input = QLineEdit()

salary_label = QLabel("Salary ($):")
salary_input = QLineEdit()

rate_label = QLabel("Bonus Rate (e.g. 0.10):")
rate_input = QLineEdit("0.10")

calc_button = QPushButton("Calculate Bonus")
calc_button.clicked.connect(calculate_bonus)

result_label = QLabel(HEADER)
result_label.setFont(QFont("Courier New", 10))

layout = QVBoxLayout()
layout.addWidget(role_label)
layout.addWidget(role_box)
layout.addWidget(first_label)
layout.addWidget(first_input)
layout.addWidget(last_label)
layout.addWidget(last_input)
layout.addWidget(salary_label)
layout.addWidget(salary_input)
layout.addWidget(rate_label)
layout.addWidget(rate_input)
layout.addWidget(calc_button)
layout.addWidget(result_label)

window.setLayout(layout)
window.show()
app.exec_()