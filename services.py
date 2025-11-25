
#export libraries
from difflib import get_close_matches
from datetime import datetime


#my dictionary with the library information
booksInventory = [
    {'name': 'Cien años de soledad', 
     'category':'novel',
     'author':'Daniel Garcia Marquez', 
     'price': 26000, 
     'quantity': 60},

    {'name': 'El señor de los anillos',
      'category':'Novel',
      'author':'.R.R. Tolkien',
      'price': 28000,
        'quantity': 50},

    {'name': '1984', 
     'category':'Novel',
     'author':'George Orwell',
       'price': 30000,
         'quantity': 40},

    {'name': 'Don Quijote de la Mancha',
      'category':'novel',
      'author':'Miguel de Cervantes',
        'price': 35000,
          'quantity': 55},

    {'name': 'El retrato de Dorian Gray',
      'category':'novel',
      'author':'Oscar Wilde',
        'price': 30000, 
        'quantity': 35},

]




#Sales will be stored here
sales = []


#add a new book

def addBook(name, author, price, quantity, category):
    book = {
        "name": name,
        "author": author,
        "price": price,
        "quantity": quantity,
        "category": category
    }
    booksInventory.append(book)
    print(f"Book '{name}' aggregate")

#see all books
def showBooks():
    if not booksInventory:
        print(" There are no registered books.\n")
        return

    
    for i, book in enumerate(booksInventory, start=1):
        print(f"\nBOOK NUMBER {i}")
        print("-------------------------------")
        for clave, valor in book.items():
            print(f" {clave.capitalize()}: {valor}")
        

#search for books
def searchBook(name):
    for book in booksInventory:
        if book["name"].lower() == name.lower():
            return book
    return None

#See matches in other functions
def similarSearch(name):
    names = [book["name"] for book in booksInventory]
    coincidences = get_close_matches(name, names, n=1, cutoff=0.3)

    if coincidences:
        return searchBook(coincidences[0])
    return None

#update books
def update(name, newName=None, author=None, price=None, quantity=None, category=None):
    book = searchBook(name)
    if not book:
        print(" The book does not exist")
        return False

    if newName: book["name"] = newName
    if author: book["author"] = author
    if price is not None: book["price"] = price
    if quantity is not None: book["quantity"] = quantity
    if category : book["category"] = category
    print("========================")
    print(f" Book '{name}' update.\n")
    return True

#delete a book
def delete(name):
    book = searchBook(name)
    if book:
        booksInventory.remove(book)
        print(f"Book'{name}' eliminate.\n")
        return True

    print("The book does not exist\n")
    return False


#register sale
def registerSale(cliente, nameBook, amount, discount):
    book = similarSearch(nameBook)

    if not book:
        print(" Book not found...\n")
        return False

    if book["quantity"] < amount:
        print(" booksInventory insuficiente.\n")
        return False

    book["quantity"] -= amount

    totalGross = book["price"] * amount
    totalNet = totalGross - (totalGross * discount / 100)

    sale = {
        "cliente": cliente,
        "libro": book["name"],
        "author": book["author"],
        "amount": amount,
        "discount": discount,
        "totalGross": totalGross,
        "totalNet": totalNet,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    sales.append(sale)
    print(" Registered sale.\n")
    return True


#show book ranking

def topBest():
    if not sales:
        print(" No sales recorded.")
        return

    count = {}

    for v in sales:
        book = v["libro"]
        count[book] = count.get(book, 0) + v["amount"]

    top3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]

    print(" Top 3 best selling books:")
    for book, cant in top3:
        print(f"- {book}: {cant} units")

#search for actors
def byAuthor():
    if not sales:
        print(" No sales recorded.")
        return

    authors = {}

    for v in sales:
        author = v["author"]
        authors[author] = authors.get(author, 0) + v["totalNet"]

    print("Total sales by author:")
    for author, total in authors.items():
        print(f"- {author}: ${total}")

#total price of the book
def totalIncome():
    gross = sum(v["totalGross"] for v in sales)
    net = sum(v["totalNet"] for v in sales)

    print(" Ingresos:")
    print(f"- Total Gross: ${gross}")
    print(f"- Total Net : ${net}")
	