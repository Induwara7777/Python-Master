# Make the dashboard using if elif & else statement
# Dashboard

print("===========Dashboard===========")
print("1. Profile")
print("2. Settings")
print("3. Logout")

choice = input("Enter the number of your choice: ")

if choice == "1":
   print("Name = Induwara\nAge = 19\nLive in Gampaha\nPhone Number = +94769881621\nEmail = shidattoinduwa22@gmail.com")
elif choice == "2":
   print("1.Change the Name\n2. Change the Phone number or Email\n3.Change the Another Setting")
elif choice == "3":
   print("logged Out")
else:
   print("Invalid Choice")