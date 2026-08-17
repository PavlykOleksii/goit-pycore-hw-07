from models import AddressBook, Record

book = AddressBook()

john = Record("John")
john.add_phone("1234567890")
book.add_record(john)

print(book.find("John"))