## print name, city, age 
def print_personal_info():
    try:
        name = str(input("input your name: "))
        age = int(input("input your age: "))
        city = str(input("input your city: "))
        print(f"Hi everyone, My name is {name}, {age} years old. I live in {city}!")
    except FileNotFoundError as error:
        print(f"Error: you input wrong value {error}!")

def print_personal_info_update():
    while True:
        name = input("Input your name: ").strip()
        if name.replace(" ", "").isalpha():
            break
        print("❌ Invalid name! Name must contain only letters.")
    
    while True:
        age = input("Input your age: ").strip()
        if age.isdigit() and int(age) > 0:
            break
        print("❌ Invalid age! Age must contain only digit.") 

    while True:
        city = input("Input your city: ").strip()
        if city.replace(" ", "").isalpha():
            break
        print("❌ Invalid city! City must contain only letters.")

    print(f"Hi everyone, My name is {name}, {age} years old. I live in {city}!")

## dien tich hình chữ nhật
def dien_tich_rectangle(dai, rong):
    return dai*rong

## Chuyển đổi nhiệt độ từ Celsius sang Fahrenheit: °F = (°C x 1.8) + 32 hoặc °F = (°C x 9/5) + 32
def convert_celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def convert_celsius_to_fahrenheit_update(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return f"{celsius}°C = {fahrenheit:.2f}°F"

## Tính BMI (chỉ số khối cơ thể):  BMI = Cân nặng (kg) / [Chiều cao (m)]²
def calculate_bmi(weight, height):
    bmi = weight / (height**2)
    return f"BMI = {bmi:.2f} (due to {weight}kg / {height}m²)"

## xét loại học sinh: Điểm >= 8.5: Giỏi, >= 7.0: Khá, >= 5.0: Trung bình, < 5.0: Yếu
def arrange_scores():
    while True:
        score = float(input("Input student's score: "))
        if score < 0 or score > 10:
            print("❌ Invalid value! Please enter a score from 0 to 10.")
            continue

        if score >= 8.5:
            return f"Excellent!"
        elif score >= 7:
            return "Good!"
        elif score >= 5:
            return "Medium!"
        else: 
            return "Bad!"

def arrange_scores_do_while():
    while True:
        score = float(input("Input student's score: "))
        if 0 <= score <= 10:
            break
        print("❌ Invalid value! Please enter a score from 0 to 10.")

    if score >= 8.5:
        return f"Excellent!"
    elif score >= 7:
        return "Good!"
    elif score >= 5:
        return "Medium!"
    else: 
        return "Bad!"

def arrange_scores_for():
    for _ in range(3):
        score = float(input("Input student's score: "))
        if 0 <= score <= 10:
            if score >= 8.5:
                return f"Excellent!"
            elif score >= 7:
                return "Good!"  
            elif score >= 5:
                return "Medium!"
            else: 
                return "Bad!"
        print("❌ Invalid value! Please enter a score from 0 to 10.") 
    print("❌ Input more than 3 times !")

## In bảng cửu chương: 2*1 >> 2*10
def print_multiplication_table_fix():
    for x in range(1, 11):
        for y in range(1, 11):
            print(f"{x} * {y} = {x*y}")

def print_multiplication_table_update():
    result = ""
    for x in range(1, 11):
        for y in range(1, 11):
            result += f"{x} * {y} = {x*y}\n"
    return result

def multiplication_table_yield_1():
    for x in range(1, 11):
        for y in range(1, 11):
            yield f"{x} * {y} = {x*y}"

def multiplication_table_yield_2():
    def gen():
        for x in range(1, 11):
            for y in range(1, 11):
                yield f"{x} * {y} = {x*y}"

    for line in gen():   # chạy generator ngay trong hàm
        print(line)

def multiplication_table_generator_exp():
    #case 1:
    gen = (f"{x} * {y} = {x*y}" for x in range(1, 11) for y in range(1, 11))
    # case 2:
    # gen = (
    #     f"{x} * {y} = {x*y}"
    #     for x in range(1, 11)
    #     for y in range(1, 11)
    # )
    for line in gen:
        print(line)

## Tính tổng các số từ 1 đến n
def total_from_1_to_n(n: int):
    sum = 0
    for x in range(1, n + 1):
        sum += x
    return sum

## list số chẵn, số lẻ trong khoảng cho trước
def list_even_odd():
    # listResult = []
    listEven = []
    listOdd = []
    while True:
        numStart = int(input("Please input the starting number: "))
        numEnd = int(input("Please input the ending number: "))
        if numEnd <= numStart:
            print(f"The wrong value, please re-input!")
            continue
        else:
            break
        
    for x in range(numStart, numEnd + 1):
        if x % 2 == 0:
            listEven.append(x)
        else:
            listOdd.append(x)
    print(f"List Even numbers: {listEven}")
    print(f"List Odd numbers:  {listOdd}")

## Đếm số chẵn, số lẻ trong khoảng cho trước
def count_even_odd_case1():
    while True:
        numStart = int(input("Start: "))
        numEnd = int(input("End: "))
        if numEnd > numStart:
            break
        print("Wrong range!")

    even = 0
    odd = 0

    for x in range(numStart, numEnd + 1):
        if x % 2 == 0:
            even += 1
        else:
            odd += 1

    print("Even:", even)
    print("Odd:", odd)

def count_even_odd_while():
    while True:
        a = int(input("Start: "))
        b = int(input("End: "))
        if b > a:
            break
        print("Please input again!")
    Odd = []
    Even = []
    x = a
    while x <= b:
        if x % 2 == 0:
            Even.append(x)
        else:
            Odd.append(x)
        x += 1
    print(Even)
    print(Odd)

def list_even_odd_for_loop():
    while True:
        a = int(input("Start: "))
        b = int(input("End: "))
        if b > a:
            break
        print("Please input again!")
    
    Even = [x for x in range(a, b + 1) if x % 2 == 0]
    Odd = [x for x in range(a, b + 1) if x % 2 == 1]
    print(f"Even list {Even} contains: {len(Even)} numbers")
    print(f"Odd list {Odd} contains '3' number that appears {Odd.count(3)} times")

def list_even_odd_lambda():
    while True:
        a = int(input("Start: "))
        b = int(input("End: "))
        if b > a:
            break
        print("Input again!!!")

    nums = range(a, b + 1)
    Even = list(filter(lambda x: x % 2 == 0, nums))
    Odd = list(filter(lambda x: x % 2 == 1, nums))
    print(f"Even list {Even} contains: {len(Even)} numbers")
    print(f"Odd list {Odd} contains: {len(Odd)} numbers")

## Viết hàm đảo ngược chuỗi không dùng [::-1]
def dao_nguoc_chuoi(myString):
    newList = []
    for x in range(len(myString)):
        x -= 1
        newList.append(myString[x])
    print(newList)
    print(myString[::-1])

def dao_nguoc_chuoi_fix(myString):
    result = []
    for i in range(len(myString) - 1, -1, -1):
        result.append(myString[i])
    print(f'{"".join(result)}')

def dao_nguoc_chuoi_while(myString):
    result = ""
    x = len(myString) - 1
    while x >= 0:
        result += myString[x]
        x = x - 1
    print(result)

### Tìm phần tử lớn nhất, nhỏ nhất trong list
def min_max_number_in_list():
    mylist = []
    for _ in range(5):
        number = int(input("Input: "))
        mylist.append(number)
    print(f"Min: {min(mylist)}")
    print(f"Max: {max(mylist)}")

def min_max_number_in_list_for():
    myList = []
    for _ in range(5):
        num = int(input("Input number: "))
        myList.append(num)
    maxNum = myList[0]
    minNum = myList[0]

    for x in myList:
        if x > maxNum:
            maxNum = x
        if x < minNum:
            minNum = x
    print(f"Min: {minNum}")
    print(f"Max: {maxNum}")

def min_max_number_in_list_sorted(nums):
    numsSorted = sorted(nums)
    print(f"Min: {numsSorted[0]}")
    print(f"Max: {numsSorted[-1]}")

def min_max_has_object():
    students = [
        ("An", 8.5),
        ("Binh", 9.2),
        ("Chi", 7.8)
    ]
    
    low = min(students, key=lambda x: x[1])
    top = max(students, key=lambda x: x[1])
    print(f"Min: {low},\nmax: {top}")
    print(f"Name by min: {low[0]},\nname by max: {top[0]}")

# Loại bỏ phần tử trùng lặp trong list
def remove_duplicate_number():
    myList = [3, 7, 2, 5, 4, 9, 4]
    myListBySet = set()
    result =[]
    for i in myList:
        if i not in myListBySet:
            myListBySet.add(i)
            result.append(i)

    print(result)

def remove_duplicate_number_notSet():
    myList = [3, 7, 2, 5, 4, 9, 4]
    result =[]
    for i in myList:
        if i not in result:
            result.append(i)

    print(result)

def remove_duplicate_number_shortly():
    myList = [3, 7, 2, 5, 4, 9, 4]
    result = list(set(myList))

    print(result)

## Đếm tần suất xuất hiện của từ trong văn bản
def count_word(word):
    context = "Today I decided to learn Python. \nPython is fun because Python helps me solve problems. \nWhen I practice Python every day, Python becomes easier and more enjoyable."
    listContext = context.splitlines()
    count = 0
    print(listContext)
    for i in listContext:
        if i == word:
            count += 1
    print(f"{word} appear {count} time")

## Tạo từ điển Anh-Việt đơn giản với chức năng tra từ
def eng_vie_dictionary():
    dictionary ={
        "nevertheless": "tuy nhien",
        "synergy": "su hiep luc",
        "proceed": "tien trinh",
        "wrap up": "ket thuc",
        "standby": "cho"
    }
    word = input("Input word: ").lower().strip()
    ## case 1
    if word in dictionary:
        result = dictionary[word]
        print(f"{result}")
    else:
        print("❌ Invalid word! Out of the dictionary")
    
    ## case 2
    if word in dictionary:
        result = dictionary.get(word)
        print(f"{result}")
    else:
        print("❌ Invalid word! Out of the dictionary")

## Quản lý danh bạ điện thoại (thêm, xóa, tìm kiếm)

def telephone_dictionary():
    dictionary = {
        "Nhi": "03418",
        "Dung": "03211",
        "Lam": "89041",
        "Tram": "1561",
        "Thanh": "02155"
    }
    while True:
        action = int(input("Input Add: 1, Delete: 2, Search: 3 >> ")) 
        if  1 <= action <= 3:
            break
        print("Invalid value - Input again!")

    if action == 1:
        addName = input("Add your name: ")
        addPhone = input("Add your phone number: ")
        dictionary[addName] = addPhone
        print(dictionary)
    elif action == 2:
        deleteName = input("Delete your name: ")
        if deleteName in dictionary:
            dictionary.pop(deleteName)
            print(f"Delete {deleteName} successfully!")
        else:
            print("❌ Invalid name! Out of dictionary")
    elif action == 3:
        searchName = input("Search your name: ").lower().strip()
        if searchName in dictionary:
            print(f"Your phone number is {dictionary.get(searchName)}")
        else:
            print("❌ Invalid name! Out of dictionary")

def telephone_dictionary_fix():
    dictionary = {
        "nhi": "03418",
        "dung": "03211",
        "lam": "89041",
        "tram": "1561",
        "thanh": "02155"
    }
    while True:
        print("\n1.Add | 2.Delete | 3. Search | 4. Exit")
        action = input("Choose action: ").strip()

        if action == "1":
            name = input("Add name: ").lower().strip()
            phone = input("Add phone number: ").strip()
            dictionary[name] = phone
            print("✅ Added successfully")

        elif action == "2":
            name = input("Delete name: ").lower().strip()
            if name in dictionary:
                dictionary.pop(name)
                print(f"✅ Deleted {name}")
            else:
                print("❌ Name not found")

        elif action == "3":
            name = input("Search name: ").lower().strip()
            phone = dictionary.get(name)
            if phone:
                print(f"📞 Phone number: {phone}")
            else:
                print("❌ Name not found")

        elif action == "4":
            print("👋 Bye!")
            break

        else:
            print("❌ Invalid action")

def telephone_dictionary_update():
    dictionary = {
        "nhi": "03418",
        "dung": "03211",
        "lam": "89041",
        "tram": "1561",
        "thanh": "02155"
    }
    while True:
        print("\n1.Add | 2.Delete | 3. Search | 4.List | 5.Exit")
        action = input("Choose action: ").strip()
        if action == "1":
            name = input("Add name: ").strip().lower()
            phone = input("Add phone: ").split()
            
            if not name or not phone:
                print("❌ Name and phone cannot be empty")
                continue
            dictionary[name] = phone
            print("✅ Added successfully")

        elif action == "2":
            name = input("Delete name: ").strip().lower()
            if name in dictionary:
                del dictionary[name]
                print(f"✅ Deleted {name}")
            else:
                print("❌ Name not found")

        elif action == "3":
            name = input("Search name: ").strip().lower()
            if name in dictionary:
                print(f"📞 Phone number: {dictionary[name]}")
            else:
                print("❌ Name not found")

        elif action == "4":
            if not dictionary:
                print("Directory is empty")
            else:
                print("\n📒 Telephone Directory:")
                for name, phone in dictionary.items():
                    print(f"{name}: {phone}")

        elif action == "5":
            print("Bye!")
            break

        else:
            print("❌ Invalid action")

## Viết hàm kiểm tra số nguyên tố
def check_prime_number():
    number = int(input("Input number: "))

    if number <= 1:
        print("No")
        return

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            print("No")
            return
            
    print("Yes")
import math
def is_prime_number():
    number = int(input("Input number: "))

    if number <= 1:
        print("No")
        return

    is_prime = True
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Yes")
    else:
        print("No")

## Viết hàm tính số Fibonacci thứ n
def count_fibonacci():
    n = int(input("Input number: "))
    if n == 0:
        print(0)
        return
    elif n == 1:
        print(1)
        return
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    print(b)

def print_fibonacci():
    n = int(input("Input number: "))

    if n == 0:
        print(0)
        return

    a, b = 0, 1
    print(a, end=" ")
    print(b, end=" ")

    for _ in range(2, n + 1):
        a, b = b, a + b
        print(b, end=" ")

# Viết hàm tìm UCLN và BCNN của 2 số
def ucln(a, b):
    if a < b:
        min = a
    else:
        min = b
    for i in range(min, 0, -1):
        if a % i == 0 and b % i == 0:
            return i

def bcnn(a, b):
    return (a * b) // ucln(a, b)

## Xử Lý File
## Đọc file text và đếm số dòng, số từ
import os
def read_file(file_path):
    if os.path.exists(file_path):
        file = open(file_path, "r")
        print(file.read())
        file.close()
    else:
        print("File not found!")

from file_handler import fileHandler


def main():
    # print_personal_info_update()
    # print(dien_tich_rectangle(-8, t))
    # print(f"Fahrenheit is {convert_celsius_to_fahrenheit(-25)}")
    # print(convert_celsius_to_fahrenheit_update(-25))
    # print(calculate_bmi(45, 1.56))
    # print(arrange_scores())
    # print(arrange_scores_do_while())
    # print(arrange_scores_for())
    #print(print_multiplication_table_fix())
    #print_multiplication_table_update()
    # for line in multiplication_table_yield_1():
    #     print(line)
    # multiplication_table_yield_2()
    # multiplication_table_generator_exp()
    # print(total_from_1_to_n(10))
    # list_even_odd()
    # count_even_odd_case1()
    # list_even_odd_for_loop()
    # list_even_odd_lambda()
    # count_even_odd_while()
    # dao_nguoc_chuoi_fix("mystring")
    # dao_nguoc_chuoi_while("mystring")
    # dao_nguoc_chuoi_advance("mystring")
    # min_max_number_in_list()
    # min_max_number_in_list_for()
    # min_max_number_in_list_sorted([3, 7, 2, 9, 4])
    # remove_duplicate_number()
    # remove_duplicate_number_shortly()
    # remove_duplicate_number_notSet()
    # count_word("Python")
    # eng_vie_dictionary()
    # telephone_dictionary()
    telephone_dictionary_update()
    # is_prime_number()
    # count_fibonacci()
    # print_fibonacci()
    # print(ucln(12, 18))
    # print(bcnn(12, 18))
    # read_file("C:\\Users\\VTU9HC\\SOURCE\\PlaywrightRobot\\test_data\\demofile.txt")
    # read_file("./test_data/demofile.txt")
    # file = fileHandler()
    # file.count_lines_in_text()
    # file.count_word_in_text("file")

    # students_1 = [
    #     ["id", "name", "age"],
    #     [1, "Nguyen Van Anh", 20],
    #     [2, "Tran Thi B", 21]
    # ]
    # # file.write_csv_list(students_1)

    # students_2 = [
    #     {"id": 1, "name": "Nguyen Van A", "age": 20},
    #     {"id": 2, "name": "Tran Thi B", "age": 21},
    #     {"id": 3, "name": "Le Van C", "age": 19}
    # ]
    # # file.write_csv_list_with_dict(students_2)
    # file.load_json("employees.json")

if __name__ == "__main__":
    main()      