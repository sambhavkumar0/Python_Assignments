import openpyxl
from openpyxl import Workbook

def create_excel_file():
    wb = Workbook()
    ws = wb.active
    ws.title = "Products"
    ws.append(["Product Name", "Price", "Quantity", "Total Price"])
    wb.save("products.xlsx")
    return "Excel file created successfully"

def read_existing_products(ws):
    products = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        products.append({
            "product_name": row[0],
            "price": row[1],
            "quantity": row[2],
            "total_price": row[3]
        })
    return products

def add_to_excel(ws, product_name, price, quantity):
    total_price = price * quantity
    ws.append([product_name, price, quantity, total_price])
    return f"Product '{product_name}' added successfully"

def remove_from_excel(ws, product_name):
    for row in ws.iter_rows(min_row=2):
        if row[0].value == product_name:
            ws.delete_rows(row[0].row, 1)
            return f"Product '{product_name}' removed successfully"
    return f"Product '{product_name}' not found"

def main():
    print(create_excel_file())
    wb = openpyxl.load_workbook("products.xlsx")
    ws = wb.active
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Add a product")
        print("2. Remove a product")
        print("3. Display existing products")
        print("4. Exit")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        if choice == "1":
            print("\nEnter details for the new product:")
            product_name = input("Product Name: ")
            try:
                price = float(input("Price per unit: "))
                quantity = int(input("Quantity: "))
                print(add_to_excel(ws, product_name, price, quantity))
                wb.save("products.xlsx")
            except ValueError:
                print("Invalid input for price or quantity. Please enter valid numeric values.")
                
        elif choice == "2":
            product_name = input("Enter the name of the product to remove: ")
            print(remove_from_excel(ws, product_name))
            wb.save("products.xlsx")
            
        elif choice == "3":
            products = read_existing_products(ws)
            print("\nExisting Products:")
            for product in products:
                print(f"Product: {product['product_name']}, Price: ${product['price']}, Quantity: {product['quantity']}, Total Price: ${product['total_price']}")
                
        elif choice == "4":
            print("Exiting program.")
            break
            
        else:
            print("Invalid choice. Please enter a valid option (1/2/3/4).")

if __name__ == "__main__":
    main()