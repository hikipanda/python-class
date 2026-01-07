print("question1")
countries=["Ghana","Benin Republic","South Africa","Semoli","Cameroon"]
print(countries[0])
print(countries[1])
print(countries[2])
print(countries[3])
print(countries[4])
print(countries)
countries[2]="Nigeria" 
print(countries)

print("question2")
fruits=["Rice","potapoes","Semo","Noodles"]
print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits)
fruits.append("beans")
fruits.insert(1, "porrage")
print(fruits)
fruits.append("amala")
fruits.append("pounded yam")
print(fruits)

print("question3")
subjects=["math","english","literature","agric","physics"]
print(subjects[0])
print(subjects[1])
print(subjects[2])
print(subjects[3])
print(subjects[4])
print(subjects)
subjects.remove("math")
print(subjects)
del subjects[3]
print(subjects)


print("question4")
students=["aisha","bola","emeka","tosin","grace"]
print(students)
students[0]="sule"
print(students)
students.insert(1, "Fatima")
print(students)
students.append("John")
print(students)
students.remove("grace")
print(students)
