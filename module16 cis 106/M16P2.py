# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 13:06:15 2026

@author: shama
"""

import os
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QMessageBox,
)

OUTPUT_FILE = "bonus_results.txt"
HEADER = (
    f"{'Role':<9} {'Name':<18} {'Email':<25} {'Salary':>11} {'Bonus':>10} {'Long-Term':>11}\n"
    + "-" * 89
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


def load_previous_records():
    if os.path.exists(OUTPUT_FILE) and os.path.getsize(OUTPUT_FILE) > 0:
        with open(OUTPUT_FILE, "r") as file:
            return file.read().rstrip("\n")
    return HEADER


def save_record_to_file(record_row):
    file_exists = os.path.exists(OUTPUT_FILE)
    with open(OUTPUT_FILE, "a") as file:
        if not file_exists or os.path.getsize(OUTPUT_FILE) == 0:
            file.write(HEADER + "\n")
        file.write(record_row + "\n")


def calculate_and_save_bonus():
    role = role_dropdown.currentText()
    first_name = first_name_input.text().strip()
    last_name = last_name_input.text().strip()

    if first_name == "" or last_name == "":
        QMessageBox.warning(main_window, "Input Error", "Please enter both first and last name.")
        return

    try:
        salary = float(salary_input.text())
        bonus_rate = float(bonus_rate_input.text())
        if salary < 0 or bonus_rate < 0:
            QMessageBox.warning(main_window, "Input Error", "Salary and bonus rate must be positive.")
            return
    except ValueError:
        QMessageBox.warning(main_window, "Input Error", "Please enter valid numeric values.")
        return

    if role == "Manager":
        employee = Manager(first_name, last_name, salary)
        long_term_text = f"${employee.long_term_bonus():,.2f}"
    else:
        employee = Employee(first_name, last_name, salary)
        long_term_text = "N/A"

    bonus_amount = employee.compute_bonus(bonus_rate)

    formatted_row = (
        f"{role:<9} {employee.fullname():<18} {employee.email:<25} "
        f"${employee.pay:>10,.2f} ${bonus_amount:>9,.2f} {long_term_text:>11}"
    )

    results_display.setText(results_display.text() + "\n" + formatted_row)
    save_record_to_file(formatted_row)

    first_name_input.clear()
    last_name_input.clear()
    salary_input.clear()
    first_name_input.setFocus()


def clear_all_records():
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)
    results_display.setText(HEADER)
    first_name_input.setFocus()


app = QApplication.instance() or QApplication([])
main_window = QWidget()
main_window.setWindowTitle("Employee & Manager Bonus Calculator")
main_window.resize(780, 450)

role_label = QLabel("Select Role:")
role_dropdown = QComboBox()
role_dropdown.addItems(["Employee", "Manager"])

first_name_label = QLabel("First Name:")
first_name_input = QLineEdit()

last_name_label = QLabel("Last Name:")
last_name_input = QLineEdit()

salary_label = QLabel("Salary ($):")
salary_input = QLineEdit()

bonus_rate_label = QLabel("Bonus Rate (e.g. 0.10):")
bonus_rate_input = QLineEdit("0.10")

calculate_button = QPushButton("Calculate & Save Bonus")
calculate_button.clicked.connect(calculate_and_save_bonus)

clear_button = QPushButton("Clear All")
clear_button.clicked.connect(clear_all_records)

results_display = QLabel(load_previous_records())
results_display.setFont(QFont("Courier New", 10))

window_layout = QVBoxLayout()
window_layout.addWidget(role_label)
window_layout.addWidget(role_dropdown)
window_layout.addWidget(first_name_label)
window_layout.addWidget(first_name_input)
window_layout.addWidget(last_name_label)
window_layout.addWidget(last_name_input)
window_layout.addWidget(salary_label)
window_layout.addWidget(salary_input)
window_layout.addWidget(bonus_rate_label)
window_layout.addWidget(bonus_rate_input)
window_layout.addWidget(calculate_button)
window_layout.addWidget(clear_button)
window_layout.addWidget(results_display)

main_window.setLayout(window_layout)
main_window.show()
app.exec_()