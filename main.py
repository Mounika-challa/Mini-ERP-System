from database import create_tables
from operations import add_product, view_products, update_stock, delete_product
from operations import create_order, total_sales, top_products

def menu():
    print("\n===== SMART ERP SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Stock")
    print("4. Delete Product")
    print("5. Create Order")
    print("6. View Total Sales")
    print("7. View Top Products")
    print("8. Exit")
    


if __name__ == "__main__":
    create_tables()

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter product name: ")
            try:
                price = float(input("Enter price: "))
                stock = int(input("Enter stock: "))
                add_product(name, price, stock)
            except:
                print("Invalid input!")

        elif choice == "2":
            view_products()

        elif choice == "3":
            try:
                product_id = int(input("Enter product ID to update: "))
                new_stock = int(input("Enter new stock: "))
                update_stock(product_id, new_stock)
            except:
                print("Invalid input!")

        elif choice == "4":
            try:
                product_id = int(input("Enter product ID to delete: "))
                delete_product(product_id)
            except:
                print("Invalid input!")

        elif choice == "5":
            try:
                product_id = int(input("Enter product ID: "))
                quantity = int(input("Enter quantity: "))
                create_order(product_id, quantity)
            except:
               print("Invalid input!")

        elif choice == "6":
            total_sales()

        elif choice == "7":
            top_products()

        elif choice == "8":
            print("Exiting...")
            break