""" medication.py
contains the medication class 
"""


class Medication():
    def __init__(self, name, amount_in_stock):
        self.name = name
        self.amountInStock = amount_in_stock
        self.observers = []  # Observer list

    def add_observer(self, prescription):
        if prescription not in self.observers:
            self.observers.append(prescription)

    def remove_observer(self, prescription):
        if prescription in self.observers:
            self.observers.remove(prescription)

    def notify_observers(self):
        for observer in self.observers:
            observer.update_stock()

    def restock(self, amount):
        self.amountInStock += amount
        self.notify_observers()

    def reduce_stock(self, amount):
        self.amountInStock -= amount
        self.notify_observers()

    def has_enough_stock(self, dosage):
        return self.amountInStock >= dosage