from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError(
                "Номер телефону повинен містити 10 цифр"
            )

        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str):
        new_phone = Phone(phone)
        self.phones.append(new_phone)

    def find_phone(self, phone: str):
        for found_phone in self.phones:
            if found_phone.value == phone:
                return found_phone

        return None

    def remove_phone(self, phone: str):
        found_phone = self.find_phone(phone)

        if not found_phone:
            raise ValueError("Немає такого номера")

        self.phones.remove(found_phone)

    def edit_phone(self, old_phone: str, new_phone: str):
        self.remove_phone(old_phone)
        self.add_phone(new_phone)

    def __str__(self):
        phones = "; ".join(
            phone.value for phone in self.phones
        )
        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones}"
        )

class AddressBook(UserDict):    
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name: str):
        if name not in self.data:
            raise ValueError("Немає такого контакту")

        del self.data[name]

class Birthday(Field):
    def __init__(self, value):
        
        super().__init__(value)