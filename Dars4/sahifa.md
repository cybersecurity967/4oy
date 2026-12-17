## 1. 📚 Kutubxona boshqaruv tizimi

### Loyiha maqsadi
Kutubxonadagi kitoblarni va ularni olish-qaytarish jarayonini boshqaradigan kichik dastur yaratish.

### Asosiy classlar

#### `Book` class
Atributlari:

```python
title
author
year
is_available
```

Methodlari:

```python
show_info()		
borrow_book()
return_book()
```

`borrow_book()` kitob bo‘sh bo‘lsa uni band qiladi.

Masalan:

```python
book = Book("Atomic Habits", "James Clear", 2018)

book.borrow_book()
```

Natija:

```text
Kitob muvaffaqiyatli olindi.
```

Kitob yana olinmoqchi bo‘lsa:

```text
Bu kitob hozir mavjud emas.
```

---

#### `Student` class

Atributlari:

```python
name
student_id
borrowed_books
```

Methodlari:

```python
show_info()
take_book(book)
return_book(book)
show_books()
```

Masalan:

```python
student = Student("Ali", 101)

student.take_book(book)
```

Natija:

```text
Ali "Atomic Habits" kitobini oldi.
```

---

### Qo‘shimcha talablar

`borrowed_books` ichida student olgan kitoblar saqlansin.

Bir student maksimum **3 ta kitob** ola olsin.

Agar 3 ta kitobi bo‘lsa:

```text
Siz maksimum 3 ta kitob olishingiz mumkin.
```

Kitob qaytarilganda:

```python
student.return_book(book)
```

Natija:

```text
Atomic Habits kutubxonaga qaytarildi.
```

### Yakuniy ishlash namunasi

```python
book1 = Book("Python", "John Smith", 2024)
book2 = Book("Clean Code", "Robert Martin", 2008)

student = Student("Ali", 101)

student.take_book(book1)
student.take_book(book2)

student.show_books()
```

Natija:

```text
Ali olgan kitoblar:

1. Python
2. Clean Code
```

---

# 2. 🛒 Mini Online Do‘kon

### Loyiha maqsadi
Mahsulotlarni ko‘rish, savatga qo‘shish va umumiy narxni hisoblash imkonini beradigan kichik OOP dastur yaratish.

### Asosiy classlar

#### `Product` class

Atributlari:

```python
name
price
quantity
```

Methodlari:

```python
show_info()
change_price()
```

Narxni encapsulation qilish ham mumkin:

```python
self.__price
```

Narxni olish:

```python
get_price()
```

Narxni o‘zgartirish:

```python
set_price(new_price)
```

Yangi narx `0` dan katta bo‘lishi kerak.

---

#### `Cart` class

Atribut:

```python
products
```

Methodlari:

```python
add_product(product)
remove_product(product)
show_cart()
total_price()
```

Masalan:

```python
phone = Product("iPhone", 1000, 5)
mouse = Product("Mouse", 20, 10)

cart = Cart()

cart.add_product(phone)
cart.add_product(mouse)
```

Savat:

```python
cart.show_cart()
```

Natija:

```text
Savat:

1. iPhone - $1000
2. Mouse - $20
```

Umumiy summa:

```python
cart.total_price()
```

Natija:

```text
Umumiy summa: $1020
```

---

### Qo‘shimcha talablar

Mahsulot soni `0` bo‘lsa savatga qo‘shilmasin:

```text
Mahsulot omborda qolmagan.
```

Mahsulot savatga qo‘shilganda ombordagi soni `1` taga kamayishi mumkin.

Masalan:

```text
iPhone ombordagi soni: 5

Savatga qo‘shildi.

iPhone ombordagi soni: 4
```

Savatdan o‘chirish:

```python
cart.remove_product(phone)
```

Natija:

```text
iPhone savatdan olib tashlandi.
```

### Kuchliroq o‘quvchilar uchun bonus

`Customer` class ham yaratsin:

```python
name
balance
cart
```

Methodlari:

```python
add_to_cart()
show_cart()
buy()
```

Masalan:

```python
customer = Customer("Ali", 1500)

customer.add_to_cart(phone)
customer.buy()
```

Natija:

```text
Xarid muvaffaqiyatli amalga oshirildi.

To'lov: $1000
Qolgan balans: $500
```