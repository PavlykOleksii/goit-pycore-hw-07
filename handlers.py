from models import AddressBook, Record


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as error:
            if "unpack" in str(error):
                return "Enter the required command arguments."

            return str(error)

        except IndexError:
            return "Enter the required command arguments."

        except KeyError:
            return "Contact not found."

    return inner


def parse_input(user_input: str):
    command, *args = user_input.strip().split()
    return command.lower(), args


@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)

    if record is None:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)

        return "Contact added."

    record.add_phone(phone)
    return "Contact updated."


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone, *_ = args
    record = book.find(name)

    if not record:
        raise ValueError("Contact not found.")

    record.edit_phone(old_phone, new_phone)
    return "Phone changed."


@input_error
def show_phone(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)

    if not record:
        raise ValueError("Contact not found.")

    return "; ".join(
        phone.value for phone in record.phones
    )


@input_error
def show_all(book: AddressBook):
    if not book.data:
        return "Address book is empty."

    return "\n".join(
        str(record) for record in book.data.values()
    )


@input_error
def add_birthday(args, book: AddressBook):
    name, birthday, *_ = args
    record = book.find(name)

    if not record:
        raise ValueError("Contact not found.")

    record.add_birthday(birthday)
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)

    if not record:
        raise ValueError("Contact not found.")

    if not record.birthday:
        raise ValueError("Birthday not found.")

    return record.birthday.value.strftime("%d.%m.%Y")


@input_error
def birthdays(args, book: AddressBook):
    upcoming_birthdays = book.get_upcoming_birthdays()

    if not upcoming_birthdays:
        return "No upcoming birthdays."

    return "\n".join(
        (
            f"{birthday['name']}: "
            f"{birthday['congratulation_date']}"
        )
        for birthday in upcoming_birthdays
    )