#I export all my functions
from services import (
   addBook,showBooks,update,delete,registerSale,topBest,byAuthor,totalIncome,similarSearch
)

#Function that validates if there is an error.
def requestNumber(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print(" Enter a valid number... :(")

#main menu
def menu():
    while True:
        print("========================")
        print("BOOKS")
        print("========================")
        print("1. Register book")
        print("2. See all")
        print("3. Consult")
        print("4. update")
        print("5. Eliminate")
        print("----SALES-----")
        print("6. Register sale")
        print("7. Reports")
        print("8. Exit")
        print("-"*20)
        option=input("Choose an option: ")
        


    

#user options
        if option == "1":
        
            name = input("\nName: ")
            author = input("\nAuthor: ")
            price = requestNumber("\nPrice: ")
            quantity = int(requestNumber("\nAmount: "))
            category = input("\nCategory: ")

            addBook(name, author, price, quantity, category)

        elif option == "2":
            print("--- BOOKS ---")
            showBooks()
            



        elif option == "3":
            
            print("--- BOOKS ---")
            
            word = input("\nSearch book: ")
            book = similarSearch(word)
            if book:
                print(" Result found:")
                print(book)
            else:
                print(" No similar book was found... :(")



        elif option == "4":
            
            name = input("\nName of the book to be updated:")

            print("Leave this field empty if you do NOT wish to update it.")
            new_name = input("\nNew name: ") or None
            autor = input("\nNew author: ") or None

            price_input = input("\nNew Price: ")
            price = float(price_input) if price_input else None

            quantity_input = input("\nNew amount: ")
            quantity = int(quantity_input) if quantity_input else None


            category = input("New category: ") or None

            update(name, new_name, autor, price, quantity, category)



        elif option == "5":

            name = input("\nName of the book you want to delete: ")
            delete(name)


        elif option == "6":

            customer = input("\nCustomer: ")
            book = input("Book sold: ")
            quant = int(requestNumber("Amount: "))
            disc = int(requestNumber("Discount (%): "))

            registerSale(customer, book, quant, disc)
            
        elif option == "7":
                        print("========================")
                        print("REPORTS")
                        print("========================")
                        print("\n1. Top 3 best sellers")
                        print("2. Sales by author")
                        print("3. Total revenue")

                        sub = input("Choose: ")

                        if sub == "1": topBest()
                        elif sub == "2": byAuthor()
                        elif sub == "3": totalIncome()
                        else: print(" Invalid option. .")



        elif option == "8":
            print("leaving...BYEEE!")
            break


        else:
            print(" Invalid option. Try again... :(")


if __name__ == "__main__":
    menu()




	