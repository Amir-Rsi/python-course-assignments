"""
In the name of God.

Created on Mon Nov  9 19:02:50 2026

@author: Amir Rasuli

L5 & L6 assignments
"""
#1 ======================================================================
def odd_numbers(start, end):
    result = []
    for i in range(start, end):
        if i % 2 == 1:
            result.append(i)
    return result

numbers = odd_numbers(20, 50)
print(numbers)
            
#2 ======================================================================
def reverse_count(start,end,step):
    result=[]
    for i in range(start,end,step):
        result.append(i)
    return (result)
reverse=reverse_count(20,0,-1)
print(reverse)

#3 ======================================================================
def sum_range(start,end):
    total = 0
    for i in range (start,end):
        total = total + i
    return (total) 

result = sum_range(0,101)
print(result)    

#4 ======================================================================
def multiplication_table(number):
    for i in range (1,11):
        print(i ,'*', number, '=', i * number)
result = multiplication_table(7)
print(result)
   
#5 ======================================================================
def analyze_even_numbers(numbers):
    evens = []
    for i in numbers:
        if i%2==0:
            evens.append(i)
    return {"evens": evens, "count": len(evens)} 
    
numbers = [12, 7, 25, 18, 3, 40, 11, 8]
result = analyze_even_numbers(numbers)
print(result)

#6 ======================================================================
def calculate_scores(scores):
    Sum = 0
    for i in scores:
        Sum = Sum + i
        average = Sum/len(scores)
    return {"Sum": Sum, "average": average}        

scores = [15, 18, 12, 20, 16, 14, 19]
result = calculate_scores(scores)
print(result)

#7 ======================================================================
def squares(numbers):
    squares =[]
    for i in numbers:
        p = i * i
        squares.append(p)
    return (squares) #[4, 16, 36, 64, 100]

numbers = [2, 4, 6, 8, 10]
result = squares(numbers)
print(result)

#8 ======================================================================
def collect_numbers():
    count = input("enter the number count: ")
    if count.isdigit():
        count=int(count)
        user_numbers = []
        for i in range (1,count+1):
                count = int(input("enter the number: "))
                user_numbers.append(count)
        return (user_numbers)
    else:
        print("enter a non negative, valid number")
    
result = collect_numbers()
print(result)

#9 ======================================================================
def find_number():
    numbers = [4, 9, 15, 23, 42, 56, 71]
    target = int(input("enter a random number: "))
    for i in numbers:
        if target in numbers:
            return True
        else:
            return False

result = find_number()
print(result)

#10 ======================================================================
def skip_multiples_of_three(start, end):
    result = []
    for i in range (start,end):
        if i%3==0:
            continue
        result.append(i)
    return(result)
result = skip_multiples_of_three(15,45)
print(result)

#11 ======================================================================
def loop_stopsum_until_zero(max_count):
    max_count = 0
    for i in range (10):
        number = float(input (f"enter a random number {i+1}: "))
        if number == 0 :
            break
        else:        
            max_count += number
    return (max_count)    
result = loop_stopsum_until_zero(10)
print(result)

#12 ======================================================================
def format_students(students):
    result=[]
    for name,age in students:
        result.append([name,age])
    return result
students = [
("Ali", 22),
("Sara", 19),
("Reza", 25),
("Nima", 20),
("Mina", 23)
]
result = format_students(students)
print(result)

#13 ======================================================================
def filter_students_by_grade(students, min_grade):
    top = []
    for name,score in students:
        if score>=min_grade:
            top.append(name)
    return (top)
    
students = [
("Ali", 18),
("Sara", 12),
("Reza", 9),
("Mina", 20),
("Nima", 14)
]
result = filter_students_by_grade(students, 15)
print(result)

#14 ======================================================================
def calculate_cart(products):
    result=[]
    final_total = 0
    for name,price,stock in (products):
        total = price * stock
        result.append([name,total])
        final_total += total
    return (result),('final total = ',final_total) 
    
products = [
("Laptop", 50000, 2),
("Mouse", 800, 3),
("Keyboard", 1500, 2),
("Monitor", 12000, 1)
]
result = calculate_cart(products)
print(result)

#15 ======================================================================
def search_user(users):
    user_name = input("enter name: ")
    for row, name, status in users:
        if user_name == name:
            return (row, name, status)


users = [
(1, "ali", "active"),
(2, "sara", "inactive"),
(3, "reza", "active"),
(4, "mina", "inactive"),
(5, "nima", "active")
]
result = search_user(users)
print(result)

#16 ====================================================================== 
def analyze_students(students):
    # 1. info of all students
    info = []
    for name, age, score in students:
        info.append(f'name: "{name}" ,age: {age} ,score: {score}')

    # 2. students with score under 10
    under10 = []
    for student in students:
        if student[2] < 10:
            under10.append(student)

    # 3. average score
    total = 0
    for student in students:
        total += student[2]
    average = total / len(students)

    # 4. top student
    top_student = students[0]
    for student in students:
        if student[2] > top_student[2]:
            top_student = student

    # 5. students above average
    above_average = []
    for student in students:
        if student[2] > average:
            above_average.append(student)

    return {
        "students_info": info,
        "under10": under10,
        "average": average,
        "top_student": top_student,
        "above_average": above_average,
    }

students = [
("Ali", 22, 18),
("Sara", 20, 15),
("Reza", 23, 9),
("Mina", 21, 20),
("Nima", 19, 12),
("Amir", 24, 7)
]   

result = analyze_students(students)
print(result)

#17 ======================================================================
def count_with_while(start, end):
    numbers=[]
    i=start
    while i<end:
        numbers.append(i)
        i+=1
    return(numbers)
result = count_with_while(1, 21)
print(result)
    
#18 ======================================================================
def custom_range(start, stop, step):
    result=[]
    while start < stop:
        result.append(start)
        start += step
    return result
custom_range(
    start = int(input ("start: ")),
    stop = int(input ("stop: ")),
    step = int(input("step"))
    )
result = custom_range(15, 67, 4)
print (result)

#19 ======================================================================
def sum_to_n_while(n):
    numb1 = 0
    total = 0
    while numb1 < n :
        numb1+=1
        total+=numb1
    return (total)
sum_to_n_while(n = int(input ("enter a positive number: ")))    
result = sum_to_n_while(15)
print(result)

#20 ======================================================================
def get_valid_number():

    while True:
        answer = int(input ("enter number: "))
        if answer >0 and answer < 100:
            return (answer)
result = get_valid_number()
print(result)

#21 ======================================================================
#a
def sum_until_zero_conditional():
    total = 0
    numbb1 = None
    while numbb1 != 0:
        numbb1 = float(input("enter a number: "))
        total +=numbb1
    return ("total= ",total)
result = sum_until_zero_conditional()
print(result)
#b ------------------------------------------------------------
def sum_until_zero_break():
    total = 0
    while True: 
        numbb1= float(input("enter a number: "))
        total += numbb1
        if numbb1 ==0:
            break
    return ("total= ",total)

result = sum_until_zero_break()        
print(result)
      
#22 ======================================================================
#a
def login_break(correct_password):
    correct_password = "python123"
    while True:
        pass2 = input ('enter password')
        if pass2 == correct_password:
            return ("login successful")
            break
        else:
            print ("password is wrong")
result = login_break(correct_password="python123")
print(result)

#b---------------------------------------------------------        
def login_conditional(correct_password): 
    correct_password= "python123"
    pass2 = input("enter password: ")
    while pass2 != correct_password:
        pass2= input("enter password: ")
    return("successful")
result = login_conditional(correct_password="python123")
print(result)

#23 ======================================================================
def login_with_limit(correct_password, max_attempts):
    attempts = 0
    while attempts < max_attempts:
        user_password = input("enter password: ")
        attempts += 1
        if user_password == correct_password:
            print("access granted")
            return True
        remaining = max_attempts - attempts
        if remaining > 0:
            print("remaining chances =", remaining)
    print("account locked")
    return False
result = login_with_limit(correct_password= "admin123", max_attempts=3)
print(result)

#24 ======================================================================
#a
def guess_number_break(secret_number):
    secret_number = 13
    guessed_numbers= []
    while True:
        user_number = int(input("enter a number between 1 and 20: "))
        guessed_numbers.append(user_number)
        if user_number >21 or user_number<1:
            print("not allowed")
        else:
            if user_number == secret_number:
                print ("correct")
                break
            elif user_number > secret_number:
                print("too high!")
            else:
                print ("too low")
    print("guessed numbers: ",guessed_numbers)       

result = guess_number_break(13)
print(result)

#b-----------------------------------------------------------------
def guess_number_conditional(secret_number):
    guessed_numbers= []
    secret_number = 13
    user_number = int(input("enter a number between 1 and 20: "))
    guessed_numbers.append(user_number)

    while user_number != secret_number and user_number <21 and user_number>0:
        if user_number > secret_number:
            print("too high!")
        else:
            print ("too low")
        user_number = int(input("enter a number between 1 and 20: "))
        guessed_numbers.append(user_number)
    if user_number == secret_number:
        print ("correct")
    else:
        print("not allowed") 
    print("guessed numbers: ",guessed_numbers)       

result = guess_number_conditional(13)
print(result)

#25 ======================================================================
def user_management_menu(users):
    while True:
        choice = input("""===== User Management =====
choose from the menu below:
1. Add User
2. Show Users
3. Search User
4. Exit
:> """)

        if choice == "1":
            new_user = input("enter user name: ")
            users.append(new_user)
            print("user added")
        elif choice == "2":
            if users:
                print(users)
            else:
                print("no users yet")
        elif choice == "3":
            searched_username = input("enter the user name you're searching for: ")
            if searched_username in users:
                print("username found")
            else:
                print("not found")
        elif choice == "4":
            print("goodbye")
            return users
        else:
            print("invalid choice")


users = []
result = user_management_menu(users)
print(result)
