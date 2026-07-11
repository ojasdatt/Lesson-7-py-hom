shelf_1 = ["Harry potter","Rose","The mender","Bodyguard","Gift"]
print("Library books for shelf 1:", len(shelf_1))
print("First book:",["Harry potter"])
print("Final book:",shelf_1[-1])
print("First three books:",shelf_1[:3])


shelf_1.append("Intelect")
print("\nBooks after adding Intelect:",shelf_1)
shelf_1.remove("Gift")
print("\nBooks after removing Gift:",shelf_1)
shelf_1.reverse()
print("\nBooks after being reversed:",shelf_1)
shelf_1.sort()
print("\nBooks sorted in alphebetical order:",shelf_1)

Librarian = {"name":"Mr.Aaryan", "Age":1356789, "Experience":1356770}
print("\nteacher Aaryan's profile",Librarian)

print("Experience:",Librarian.get("experience", "Not found"))
Librarian["Experience"] = 6
Librarian["Email"] = "Aaryan@Library.com"
Librarian.pop("Experience")
print("Updated teacher profile:", Librarian)

roll_numbers = [1,2,3,4,5]
shelf_1 = ["Harry potter","Rose","The mender","Bodyguard","Intelect"]
book_directory = dict(zip(roll_numbers, shelf_1))
print("\nBook Directory", book_directory)
print("Book at roll 3:", book_directory[3])