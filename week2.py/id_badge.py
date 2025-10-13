

# ID Badge Generator with predefined details

# Your details
first_name = "Etienne"
last_name = "Marakavi"
email = "mar19080@byui.edu"
phone = "+27 78 1961287"
job_title = "Job hunter Refugee"
id_number = "871227 6435 26 2"

# Apply formatting
last_name = last_name.upper()
job_title = job_title.title()
email = email.lower()

# Display the formatted ID card
print("The ID Card is:")
print("----------------------------------------")
print(f"{last_name}, {first_name}")
print(job_title)
print(f"ID: {id_number}\n")
print(email)
print(phone)
print("----------------------------------------")

