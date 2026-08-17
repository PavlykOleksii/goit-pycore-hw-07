# from datetime import datetime

# date = datetime.strptime(
#     "25.08.1990",
#     "%d.%m.%Y"
# )

# print(date)
# print(type(date))
from collections import UserDict
from datetime import datetime


class Field:
    def __init__(self, value: str):
        self.value = value

    def __str__(self):
        return str(self.value)

class Birthday(Field):
    def __init__(self, value: str):
        try:
            datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError(
                "Invalid date format. Use DD.MM.YYYY"
            )
        super().__init__(value)