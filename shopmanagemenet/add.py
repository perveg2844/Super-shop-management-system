from data import students_dic, DEFAULT_MESSAGE, find_student, get_student_identity
# FUNCTION: Add a new student
def add_student():
    print("\n--- Add New Product ---")
    student_id = input("Enter Product ID: ").strip()

    if not student_id:
        print("Product ID cannot be empty.")
        return
    if find_student(student_id) is not None:
        print("This Product ID already exists!")
        return

    name = input("Enter Product Name: ").strip()
    department = input("Enter Catagory: ").strip()

    try:
        age = int(input("Enter Discount Price: "))
        marks = float(input("Enter price: "))

        if age <= 0 or not 0 <= marks <= 100:
            print("Invalid price.")
            return

    except ValueError:
        print("Please enter valid price.")
        return

    # DICTIONARY: Store one student's information
    student = {
        "product_id": student_id,
        "product_name": name,
        "discount price": age,
        "catagory": department,
        "price": marks
    }

    # LIST: Add the dictionary to the list
    students_dic.append(student)

    print("Product added successfully!")
