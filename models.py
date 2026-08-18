from collections import UserDict
from datetime import datetime, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value: str):
        if not value.isdigit() or len(value) != 10:
            raise ValueError(
                "Номер телефону повинен містити 10 цифр"
            )

        super().__init__(value)


class Birthday(Field):
    def __init__(self, value: str):
        try:
            birthday_date = datetime.strptime(
                value,
                "%d.%m.%Y"
            )
        except ValueError as error:
            raise ValueError(
                "Invalid date format. Use DD.MM.YYYY"
            ) from error

        super().__init__(birthday_date)


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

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
        old_phone_object = self.find_phone(old_phone)

        if not old_phone_object:
            raise ValueError("Немає такого номера")

        new_phone_object = Phone(new_phone)
        phone_index = self.phones.index(old_phone_object)

        self.phones[phone_index] = new_phone_object

    def add_birthday(self, birthday: str):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones = "; ".join(
            phone.value for phone in self.phones
        )

        if self.birthday:
            birthday = self.birthday.value.strftime(
                "%d.%m.%Y"
            )
        else:
            birthday = "Немає запису про день народження."

        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones}, "
            f"Birthday: {birthday}"
        )


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name: str):
        if name not in self.data:
            raise ValueError("Немає такого контакту")

        del self.data[name]

    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        upcoming_birthdays = []

        for record in self.data.values():
            if not record.birthday:
                continue

            birthday = record.birthday.value
            birthday_this_year = self._birthday_for_year(
                birthday,
                today.year
            )

            if birthday_this_year < today:
                birthday_this_year = self._birthday_for_year(
                    birthday,
                    today.year + 1
                )

            days_until_birthday = (
                birthday_this_year - today
            ).days

            if 0 <= days_until_birthday <= 7:
                congratulation_date = birthday_this_year

                if congratulation_date.weekday() == 5:
                    congratulation_date += timedelta(days=2)

                elif congratulation_date.weekday() == 6:
                    congratulation_date += timedelta(days=1)

                upcoming_birthdays.append(
                    {
                        "name": record.name.value,
                        "congratulation_date": (
                            congratulation_date.strftime(
                                "%d.%m.%Y"
                            )
                        ),
                    }
                )

        return upcoming_birthdays

    @staticmethod
    def _birthday_for_year(birthday, year):
        try:
            return birthday.replace(year=year).date()
        except ValueError:
            return birthday.replace(
                year=year,
                month=2,
                day=28
            ).date()