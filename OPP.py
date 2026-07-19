#OOP (Object-Oriented Programming) — бул Объектке багытталган программалоо дегенди билдирет. Python тилиндеги эң негизги
#программалоо ыкмаларынын бири. OOP программаны объекттер жана класстар аркылуу уюштурууга жардам берет.

#Класс деген эмне?
#Класс — бул объект түзүү үчүн шаблон (чийме).
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(f"{self.brand} жүрүп жатат.")
#Объект деген эмне?
#Объект — класстан түзүлгөн конкреттүү нерсе.
car1 = Car("Toyota", "Ак")
car2 = Car("BMW", "Кара")
#Class (класс) — шаблон.
#Object (объект) — ошол шаблондон жасалган нерсе.
#Элестет, сен үйдүн долбоорун чийдиң. Ал долбоордун өзү үй эмес. Ошол долбоор боюнча курулган ар бир үй — бул объект.

print(car1.brand)
print(car2.color)

car1.drive()
#Бул жерде:
#Car — класс.
#car1 жана car2 — объекттер.

#Эмне үчүн OOP колдонулат?
#Кодду кайра колдонууга болот.
#Долбоор чоңойгондо башкаруу оңой болот.
#Код түшүнүктүү жана тартиптүү жазылат.
#Django, Flask сыяктуу көптөгөн Python фреймворктору OOP негизинде иштейт.

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def info(self):
        print(f"Аты: {self.name}")
        print(f"Баасы: {self.price} сом")


product1 = Product("Мини ноутбук", 35000)
product2 = Product("Китеп", 1200)
product1.info()
product2.info()

#__init__() деген эмне?
#Объект түзүлгөндө автоматтык түрдө иштеген метод.


class Laptop:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
laptop=Laptop('Lenovo','ThinkPad','45000')
print(laptop.brand)
print(laptop.model)
print(laptop.price)
