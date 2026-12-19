"""
Create customer_processor.py.

Your program should:
1. Store a customer's name with extra spaces.
2. Store an email address with extra spaces.
3. Store a customer complaint in uppercase.
4. Remove extra spaces using strip().
5. Convert the complaint to lowercase.
6. Replace "late delivery" with "delivery delay".
7. Display the cleaned customer information using f-strings.
8. Display the total number of characters in the cleaned complaint.

"""

customer_name = "    John  "
email = "    john0002@test.com      "
customer_complaint = "I need help here! I got a late delivery."
New_customer_complaint = customer_complaint.upper()
clean_customer_name = customer_name.strip()
clean_email = email.strip()
latest_customer_complaint = New_customer_complaint.lower()
replaced_customer_complaint = New_customer_complaint.replace("late delivery", "delivery delay")
print("Clean customer name: ", clean_customer_name)
print("Clean customer name :", clean_email) 
print(f"My name is {clean_customer_name}, my email is {clean_email}, and my complain is about {replaced_customer_complaint}")

message = "I need help with my payment"
languages = message.split(" ")
print(languages)

