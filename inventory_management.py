products = []

while True:
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        products.append({
            "name": name,
            "quantity": quantity,
            "price": price
        })

        print("Product added successfully!")

    elif choice == "2":
        if not products:
            print("No products available.")
        else:
            print("\nProduct List:")
            for i, p in enumerate(products, start=1):
                print(f"{i}. {p['name']} - Qty: {p['quantity']} - Price: ₹{p['price']}")

    elif choice == "3":
        search = input("Enter Product Name: ")

        for p in products:
            if p["name"].lower() == search.lower():
                print("Product Found:")
                print("Name:", p["name"])
                print("Quantity:", p["quantity"])
                print("Price:", p["price"])
                break
        else:
            print("Product not found.")

    elif choice == "4":
        name = input("Enter Product Name to Update: ")

        for p in products:
            if p["name"].lower() == name.lower():
                p["quantity"] = int(input("Enter New Quantity: "))
                p["price"] = float(input("Enter New Price: "))
                print("Product updated successfully!")
                break
        else:
            print("Product not found.")

    elif choice == "5":
        name = input("Enter Product Name to Delete: ")

        for p in products:
            if p["name"].lower() == name.lower():
                products.remove(p)
                print("Product deleted successfully!")
                break
        else:
            print("Product not found.")

    elif choice == "6":
        print("Thank you for using Inventory Management System!")
        break

    else:
        print("Invalid choice!")