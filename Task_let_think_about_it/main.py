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
        self.validate(value)
        super().__init__(value)

    @staticmethod
    def validate(value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_value):
        #Додає новий телефон до списку
        phone = Phone(phone_value)
        self.phones.append(phone)

    def remove_phone(self, phone_value):
        #Видаляє телефон за значенням
        self.phones = [p for p in self.phones if p.value != phone_value]

    def edit_phone(self, old_value, new_value):
        #Редагує номер телефону
        for phone in self.phones:
            if phone.value == old_value:
                Phone.validate(new_value)
                phone.value = new_value
                return
        raise ValueError("Старий номер не знайдено")

    def find_phone(self, phone_value):
        #Повертає об’єкт Phone за значенням
        for phone in self.phones:
            if phone.value == phone_value:
                return phone
        return None

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    def add_record(self, record):
        #Додає запис до адресної книги
        self.data[record.name.value] = record

    def find(self, name):
        #Повертає запис за ім’ям або None
        return self.data.get(name)

    def delete(self, name):
        #Видаляє запис за ім’ям
        if name in self.data:
            del self.data[name]

# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

 # Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

# Видалення запису Jan
book.delete("Jane")