#!/usr/bin/env python3

class Coffee:
    """Represents a coffee in the bookstore."""

    def __init__(self, size, price):
        """Initialize a coffee with a size and price."""
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        """Set size, ensuring it is Small, Medium, or Large."""
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Leave a tip, increasing the price by 1."""
        print("This coffee is great, here’s a tip!")
        self.price += 1   