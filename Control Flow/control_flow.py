# Python control flow
# Simple Login System using if / else statement

#Databse of users
users ={

          "Induwara" : "Induwara@2007",
          "Chamila" : "Amma@197978",
          "Nivindu" : "Nivi@0000!"

}

username = input("Enter the Username: ")
password = input(str("Enter the password: "))

if username in users:
   if users[username] == password:
      print(f"Welocome to { username } Dashboard")
   else:
      print("Wrong Password")
else: 
      print("Incorrect username")