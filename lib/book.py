#!/usr/bin/env python3

class Book:

    """Represents a book in the bookstore."""

    def __init__(self, title, page_count):
        """Initialize a book with a title and page count."""
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Set page count, ensuring it is an integer."""
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning a page."""
        print("Flipping the page...wow, you read fast!")       
    
        