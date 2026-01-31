# Модуль 6 система для управління адресною книгою.
from collections import UserDict

class Field: # class for working with fields
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field): # class for working with names
    def __init__(self, value):
        if not value:
            raise ValueError("Name is required")
        super().__init__(value)


class Phone(Field): # class for working with phone numbers
    def __init__(self, value):
        if len(value) != 10 or not value.isdigit():
            raise ValueError("Phone number must be 10 digits")
        super().__init__(value)


class Record: # class for working with records
    def __init__(self, name): 
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone): # add phone to the record
        self.phones.append(Phone(phone))

    def remove_phone(self, phone): # remove phone from the record
        phone_obj = self.find_phone(phone)
        if phone_obj:
            self.phones.remove(phone_obj)
        else:
            raise ValueError("Phone not found")

    def edit_phone(self, old_phone, new_phone): # edit phone in the record
        phone_obj = self.find_phone(old_phone)
        if not phone_obj:
            raise ValueError("Old phone not found")
        phone_obj.value = Phone(new_phone).value

    def find_phone(self, phone): # find phone in the record
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict): # class for working with address book
    def add_record(self, record): # add record to the address book
        self.data[record.name.value] = record

    def find(self, name): # find record in the address book
        return self.data.get(name)

    def delete(self, name): # delete record from the address book
        if name in self.data:
            del self.data[name]
        else:
            raise ValueError("Record not found")

    def __str__(self): # string representation of the address book
        return "\n".join(str(record) for record in self.data.values())

       
# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

 # Виведення всіх записів у книзі
     
print(book)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

# Видалення запису Jane
book.delete("Jane")

