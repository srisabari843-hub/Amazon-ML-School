product_name = input("Product name: ").strip()
quantity = int(input("Quantity: "))
unit_price = float(input("Unit price: "))
in_stock = input("Available? (yes/no): ").strip().lower() == "yes"

total_cost = quantity * unit_price

print("\n--- Order Summary ---")
print(f"Product: {product_name}")
print(f"Quantity: {quantity}")
print(f"Unit price: {unit_price:.2f}")
print(f"Total cost: {total_cost:.2f}")
print(f"In stock: {in_stock}")

print("\n--- Data Types ---")
print(type(product_name).__name__)
print(type(quantity).__name__)
print(type(unit_price).__name__)
print(type(in_stock).__name__)
