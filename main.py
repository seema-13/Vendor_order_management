# Store vendor details
vendors = []

# Store product details
products = []

# Store order details
orders = []

def add_vendor():
    """Add a new vendor to the system."""

    vendor_id = int(input("Enter Vendor ID: "))
    name = input("Enter Vendor Name: ")
    location = input("Enter Vendor Location: ")
    contact = input("Enter Contact Number: ")
    rating = float(input("Enter Vendor Rating (1-5): "))

    vendor = {
        "vendor_id": vendor_id,
        "name": name,
        "location": location,
        "contact": contact,
        "rating": rating
    }

    vendors.append(vendor)

    print("\nVendor added successfully!")

def display_vendors():
    """Display all registered vendors."""

    if not vendors:
        print("\nNo vendors registered yet.")
        return

    print("\n========== REGISTERED VENDORS ==========")

    for vendor in vendors:
        print("--------------------------------")
        print("Vendor ID:", vendor["vendor_id"])
        print("Name:", vendor["name"])
        print("Location:", vendor["location"])
        print("Contact:", vendor["contact"])
        print("Rating:", vendor["rating"])

def search_vendor():
    """Search for a vendor using Vendor ID."""

    vendor_id = int(input("Enter Vendor ID to search: "))

    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            print("\nVendor Found!")
            print("Vendor ID:", vendor["vendor_id"])
            print("Name:", vendor["name"])
            print("Location:", vendor["location"])
            print("Contact:", vendor["contact"])
            print("Rating:", vendor["rating"])
            return

    print("\nVendor not found.")

def add_product():
    """Add a new product to the system."""

    product_id = int(input("Enter Product ID: "))
    name = input("Enter Product Name: ")
    category = input("Enter Product Category: ")
    price = float(input("Enter Product Price: "))
    stock = int(input("Enter Available Stock: "))

    product = {
        "product_id": product_id,
        "name": name,
        "category": category,
        "price": price,
        "stock": stock
    }

    products.append(product)

    print("\nProduct added successfully!")

def display_products():
    """Display all available products."""

    if not products:
        print("\nNo products available.")
        return

    print("\n========== AVAILABLE PRODUCTS ==========")

    for product in products:
        print("--------------------------------")
        print("Product ID:", product["product_id"])
        print("Name:", product["name"])
        print("Category:", product["category"])
        print("Price: ₹", product["price"])
        print("Available Stock:", product["stock"])

def check_low_stock():
    """Display products with low stock."""

    if not products:
        print("\nNo products available.")
        return

    limit = int(input("Enter low stock limit: "))

    found = False

    print("\n========== LOW STOCK PRODUCTS ==========")

    for product in products:
        if product["stock"] <= limit:
            print("Product ID:", product["product_id"])
            print("Name:", product["name"])
            print("Available Stock:", product["stock"])
            print("--------------------------------")

            found = True

    if not found:
        print("\nNo low stock products found.")

def create_order():
    """Create an order for an available product."""

    if not products:
        print("\nNo products available to order.")
        return

    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter required quantity: "))

    for product in products:
        if product["product_id"] == product_id:

            if quantity <= 0:
                print("\nPlease enter a valid quantity.")
                return

            if quantity > product["stock"]:
                print("\nInsufficient stock!")
                return

            total = product["price"] * quantity

            product["stock"] -= quantity

            order = {
                "order_id": len(orders) + 1,
                "product_id": product["product_id"],
                "product_name": product["name"],
                "quantity": quantity,
                "total_amount": total
            }

            orders.append(order)

            print("\nOrder created successfully!")
            print("Order ID:", order["order_id"])
            print("Product Name:", order["product_name"])
            print("Quantity:", order["quantity"])
            print("Total Amount: ₹", order["total_amount"])

            return

    print("\nProduct not found.")

def calculate_vendor_performance():
    """Display vendor performance based on ratings."""

    if not vendors:
        print("\nNo vendors registered yet.")
        return

    print("\n========== VENDOR PERFORMANCE ==========")

    for vendor in vendors:
        rating = vendor["rating"]

        if 4.5 <= rating <= 5.0:
            performance = "Excellent Vendor"

        elif 3.5 <= rating < 4.5:
            performance = "Good Vendor"

        elif 2.5 <= rating < 3.5:
            performance = "Average Vendor"

        elif 0 <= rating < 2.5:
            performance = "Poor Vendor"

        else:
            performance = "Invalid Rating"

        print("--------------------------------")
        print("Vendor ID:", vendor["vendor_id"])
        print("Vendor Name:", vendor["name"])
        print("Rating:", rating)
        print("Performance:", performance)

def main():
    while True:
        print("\n========== SUPPLY CHAIN MANAGEMENT ==========")
        print("1. Add Vendor")
        print("2. Display All Vendors")
        print("3. Search Vendor")
        print("4. Add Product")
        print("5. Display All Products")
        print("6. Check Low Stock Products")
        print("7. Create Order")
        print("8. Calculate Vendor Performance")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_vendor()

        elif choice == "2":
            display_vendors()

        elif choice == "3":
            search_vendor()

        elif choice == "4":
            add_product()

        elif choice == "5":
            display_products()

        elif choice == "6":
            check_low_stock()

        elif choice == "7":
            create_order()

        elif choice == "8":
            calculate_vendor_performance()

        elif choice == "9":
            print("\nThank you for using Supply Chain Management System!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()