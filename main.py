from datetime import datetime, timedelta

from models import AddressBook, Record


book = AddressBook()

today = datetime.today().date()


# День народження сьогодні
john = Record("John")
john.add_phone("1234567890")
john.add_birthday(today.strftime("%d.%m.%Y"))
book.add_record(john)


# День народження через 3 дні
jane_birthday = today + timedelta(days=3)

jane = Record("Jane")
jane.add_phone("9876543210")
jane.add_birthday(jane_birthday.strftime("%d.%m.%Y"))
book.add_record(jane)


# День народження через 30 днів
bob_birthday = today + timedelta(days=30)

bob = Record("Bob")
bob.add_phone("1112223333")
bob.add_birthday(bob_birthday.strftime("%d.%m.%Y"))
book.add_record(bob)


print("Усі контакти:")

for record in book.data.values():
    print(record)


print("\nНайближчі дні народження:")

upcoming_birthdays = book.get_upcoming_birthdays()

for birthday in upcoming_birthdays:
    print(
        f"{birthday['name']}: "
        f"{birthday['congratulation_date']}"
    )