from collections import UserDict
from datetime import datetime
from datetime import datetime, timedelta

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
        self.bithday = None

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

    def add_birthday(self, birthday: str):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones = "; ".join(
            phone.value for phone in self.phones
        )

        if self.birthday:
            birthday = self.birthday.value.strftime("%d.%m.%Y")
        else:
            birthday = "Немає запису про День народження."

        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones}, "
            f"Birthday: {birthday}"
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

    def get_upcoming_birthdays(self):
        now_date = datetime.today().date()
        upcoming_birthdays = []
        for rec in self.data.values():
            if not rec.birthday:
                continue
            birthday_this_year = rec.birthday.value.replace(year=now_date.year).date()
            if birthday_this_year < now_date:
                birthday_this_year = birthday_this_year.replace(year=now_date.year + 1)
            days_until_birthday = (birthday_this_year - now_date).days
            if 0 <= days_until_birthday <= 7:
                congratulation_date = birthday_this_year
                if congratulation_date.weekday() == 5:
                    congratulation_date = congratulation_date + timedelta(days=2)
                elif congratulation_date.weekday() == 6:
                    congratulation_date = congratulation_date + timedelta(days=1)

                upcoming_birthdays.append({"name": rec.name.value, "congratulation_date": congratulation_date.strftime("%d.%m.%Y")})

        return upcoming_birthdays

class Birthday(Field):
    def __init__(self, value: str):
        try:
            birthday_date = datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError(
                "Invalid date format. Use DD.MM.YYYY"
            )
        super().__init__(birthday_date)