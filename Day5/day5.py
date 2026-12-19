
# FDE Day 5 - Order Management System

product_name = "Laptop"
product_price = 50000
quantity = 2

discount = 5000
delivery_charge = 500

# Calculate total
total_price = product_price * quantity

# Calculate final amount
final_amount = total_price - discount + delivery_charge

# Check payment eligibility
is_eligible = final_amount <= 100000

print("Product:", product_name)
print("Total Price:", total_price)
print("Discount:", discount)
print("Delivery:", delivery_charge)
print("Final Amount:", final_amount)
print("Eligible:", is_eligible)


email = "robi@example.com"

print(email.startswith("robi"))
print(email.endswith(".com"))


# FDE Day 6 - Customer Message Cleaner

customer_name = "  Rahul  "

customer_message = "   HELLO, I NEED HELP WITH MY ORDER.   "

# Remove extra spaces
clean_name = customer_name.strip()
clean_message = customer_message.strip()

# Convert message into lowercase
clean_message = clean_message.lower()

# Replace the word order
clean_message = clean_message.replace("order", "purchase")

# Display the result
print("CUSTOMER MESSAGE REPORT")

print(f"Customer Name: {clean_name}")
print(f"Original Message: {customer_message}")
print(f"Cleaned Message: {clean_message}")

print(f"Message Length: {len(clean_message)}")

print(f"Customer Name Uppercase: {clean_name.upper()}")
