patient_list = []
doctor_list = []
appointment_list = []
bill_list = []

def get_name():
    while True:
        name = input("Enter Name: ")
        if name.replace(" ", "").isalpha():
            return name
        else:
            print("Invalid Name! Only alphabets are allowed.")

def get_age():
    while True:
        age = input("Enter Age: ")
        if age.isdigit():
            age = int(age)
            if age >= 1 and age <= 120:
                return age
        print("Invalid Age! Enter age between 1 and 120.")


def get_gender():
    while True:
        gender = input("Enter Gender (Male/Female): ")
        gender = gender.lower()
        if gender == "male" or gender == "female":
            return gender.capitalize()
        else:
            print("Invalid Gender! Please enter Male or Female.")

def get_phone():
    while True:
        phone = input("Enter Phone Number: ")
        if phone.isdigit() and len(phone) == 10:
            return phone
        else:
            print("Invalid Phone Number! Enter exactly 10 digits.")

def get_patient_id():
    while True:
        patient_id = input("Enter Patient ID: ")
        if patient_id.startswith("P"):
            return patient_id
        else:
            print("Patient ID should start with P.")

def get_doctor_id():
    while True:
        doctor_id = input("Enter Doctor ID: ")
        if doctor_id.startswith("D"):
            return doctor_id
        else:
            print("Doctor ID should start with D.")

def get_experience():
    while True:
        experience = input("Enter Experience (Years): ")
        if experience.isdigit():
            return experience
        else:
            print("Experience should be a number.")

def get_amount(message):
    while True:
        amount = input(message)
        if amount.isdigit():
            return int(amount)
        else:
            print("Enter a valid amount.")
            
def add_patient():
    patient_id = "P" + str(len(patient_list) + 101)
    print("Patient ID:", patient_id)
    name = get_name()
    age = get_age()
    gender = get_gender()
    phone = get_phone()
    for patient in patient_list:
            if patient[5] == phone:
                print("Patient Already Registered.")
                return
    disease = input("Enter Disease: ")
    patient = [patient_id, name, age, gender, disease, phone]
    patient_list.append(patient)
    print("Patient Added Successfully")

def view_patient():
    if len(patient_list) == 0:
        print("No Patient Record Found")
    else:
        for patient in patient_list:
            print("Patient ID:", patient[0])
            print("Name:", patient[1])
            print("Age:", patient[2])
            print("Gender:", patient[3])
            print("Disease:", patient[4])
            print("Phone:", patient[5])

def search_patient():
    patient_id = input("Enter Patient ID: ")
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            print("Patient Found")
            print("Patient ID:", patient[0])
            print("Name:", patient[1])
            print("Age:", patient[2])
            print("Gender:", patient[3])
            print("Disease:", patient[4])
            print("Phone:", patient[5])
            found = True
            break
    if found == False:
        print("Patient Not Found")

def update_patient():
    patient_id = input("Enter Patient ID: ")
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            patient[1] = input("Enter New Name: ")
            patient[2] = input("Enter New Age: ")
            patient[3] = input("Enter New Gender: ")
            patient[4] = input("Enter New Disease: ")
            patient[5] = input("Enter New Phone Number: ")
            print("Patient Updated Successfully")
            found = True
            break
    if found == False:
        print("Patient Not Found")

def delete_patient():
    patient_id = input("Enter Patient ID: ")
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            patient_list.remove(patient)
            print("Patient Deleted Successfully")
            found = True
            break
    if found == False:
        print("Patient Not Found")

def add_doctor():
    doctor_id = "D" + str(len(doctor_list) + 101)
    print("Doctor ID:", doctor_id)
    name = get_name()
    specialization = input("Enter Specialization: ")
    experience = get_experience()
    phone = get_phone()
    for doctor in doctor_list:
        if doctor[4] == phone:
            print("Doctor Already Registered.")
            return
    doctor = [doctor_id, name, specialization, experience, phone]
    doctor_list.append(doctor)
    print("Doctor Added Successfully")

def view_doctor():
    if len(doctor_list) == 0:
        print("No Doctor Record Found")
    else:
        for doctor in doctor_list:
            print("Doctor ID:", doctor[0])
            print("Name:", doctor[1])
            print("Specialization:", doctor[2])
            print("Experience:", doctor[3])
            print("Phone:", doctor[4])

def search_doctor():
    doctor_id = input("Enter Doctor ID: ")
    found = False
    for doctor in doctor_list:
        if doctor[0] == doctor_id:
            print("Doctor Found")
            print("Doctor ID:", doctor[0])
            print("Name:", doctor[1])
            print("Specialization:", doctor[2])
            print("Experience:", doctor[3])
            print("Phone:", doctor[4])
            found = True
            break
    if found == False:
        print("Doctor Not Found")

def update_doctor():
    doctor_id = input("Enter Doctor ID: ")
    found = False
    for doctor in doctor_list:
        if doctor[0] == doctor_id:
            doctor[1] = input("Enter New Name: ")
            doctor[2] = input("Enter New Specialization: ")
            doctor[3] = input("Enter New Experience: ")
            doctor[4] = input("Enter New Phone Number: ")
            print("Doctor Updated Successfully")
            found = True
            break
    if found == False:
        print("Doctor Not Found")

def delete_doctor():
    doctor_id = input("Enter Doctor ID: ")
    found = False
    for doctor in doctor_list:
        if doctor[0] == doctor_id:
            doctor_list.remove(doctor)
            print("Doctor Deleted Successfully")
            found = True
            break
    if found == False:
        print("Doctor Not Found")

def patient_profile(patient):
    print("========== MY PROFILE ==========")
    print("Patient ID:", patient[0])
    print("Name:", patient[1])
    print("Age:", patient[2])
    print("Gender:", patient[3])
    print("Disease:", patient[4])
    print("Phone:", patient[5])

def book_appointment(patient):
    if len(doctor_list) == 0:
        print("No Doctor Found")
        print("Please Contact Hospital Administration")
        return
    print("AVAILABLE DOCTORS")
    for doctor in doctor_list:
        print("Doctor ID:", doctor[0])
        print("Doctor Name:", doctor[1])
        print("Specialization:", doctor[2])
        print()
    doctor_id = input("Enter Doctor ID: ")
    doctor_found = False
    for doctor in doctor_list:
        if doctor[0] == doctor_id:
            doctor_found = True
            while True:
                date = input("Enter Appointment Date (DD/MM/YYYY): ")
                if len(date) == 10 and date[2] == "/" and date[5] == "/":
                    break
                else:
                    print("Invalid Date Format")
            while True:
                time = input("Enter Appointment Time (HH:MM): ")
                if len(time) == 5 and time[2] == ":":
                    break
                else:
                    print("Invalid Time Format")
            already_booked = False
            for appointment in appointment_list:
                if appointment[2] == doctor_id:
                    if appointment[3] == date:
                        if appointment[4] == time:
                            already_booked = True
                            break
            if already_booked == True:
                print("Doctor is not available.")
                print("Please choose another date or time.")
            else:
                appointment = [
                    patient[0],
                    patient[1],
                    doctor_id,
                    doctor[1],
                    date,
                    time,
                    "Booked"
                ]
                appointment_list.append(appointment)
                print("Appointment Booked Successfully")
                print("Doctor:", doctor[1])
                print("Date:", date)
                print("Time:", time)
                print("Status:", "Booked")
            break
    if doctor_found == False:
        print("Doctor ID Not Found")
        print("Please Enter a Valid Doctor ID")

def view_appointment(patient):
    found = False
    for appointment in appointment_list:
        if appointment[0] == patient[0]:
            print("Patient ID:", appointment[0])
            print("Patient Name:", appointment[1])
            print("Doctor ID:", appointment[2])
            print("Doctor Name:", appointment[3])
            print("Date:", appointment[4])
            print("Time:", appointment[5])
            print("Status:", appointment[6])
            found = True
    if found == False:
        print("No Appointment Found")

def patient_login():
    patient_id = input("Enter Patient ID: ")
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            found = True
            print("Login Successful")
            while True:
                print()
                print("====== PATIENT MENU ======")
                print("1. View My Profile")
                print("2. Book Appointment")
                print("3. View Appointment")
                print("4. Logout")
                choice = int(input("Enter Your Choice: "))
                if choice == 1:
                    patient_profile(patient)
                elif choice == 2:
                    book_appointment(patient)
                elif choice == 3:
                    view_appointment(patient)
                elif choice == 4:
                    print("Logged Out Successfully")
                    break
                else:
                    print("Invalid Choice")
            break
    if found == False:
        print("Patient Not Found")

def new_patient_registration():
    patient_id = "P" + str(len(patient_list) + 101)
    print("========== NEW PATIENT REGISTRATION ==========")
    name = get_name()
    age = get_age()
    gender = get_gender()
    phone = get_phone()
    for patient in patient_list:
        if patient[5] == phone:
            print("Patient Already Registered.")
            return
    disease = input("Enter Disease: ")
    patient = [patient_id, name, age, gender, disease, phone]
    patient_list.append(patient)
    print("Registration Successful")
    print("Your Patient ID is :", patient_id)
    print("Please Remember Your Patient ID")

def generate_bill():
    patient_id = input("Enter Patient ID: ")
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            consultation = get_amount("Consultation Fee : ")
            medicine = get_amount("Medicine Charges : ")
            test = get_amount("Test Charges : ")
            total = consultation + medicine + test
            bill = [patient_id, patient[1], consultation, medicine, test, total]
            bill_list.append(bill)
            print("Hospital Bill")
            print("Patient ID:", patient_id)
            print("Patient Name:", patient[1])
            print("Consultation:", consultation)
            print("Medicine:", medicine)
            print("Tests:", test)
            print("Total Bill:", total)
            found = True
            break
    if found == False:
        print("Patient Not Found")

def view_all_appointments():
    if len(appointment_list) == 0:
        print("No Appointment Found")
    else:
        for appointment in appointment_list:
            print("Patient ID:", appointment[0])
            print("Patient Name:", appointment[1])
            print("Doctor ID:", appointment[2])
            print("Doctor Name:", appointment[3])
            print("Date:", appointment[4])
            print("Time:", appointment[5])
            print("Status:", appointment[6])

def cancel_appointment():
    patient_id = input("Enter Patient ID : ")
    found = False
    for appointment in appointment_list:
        if appointment[0] == patient_id:
            appointment[6] = "Cancelled"
            print("Appointment Cancelled Successfully")
            found = True
            break
    if found == False:
        print("Appointment Not Found")

def discharge_patient():
    patient_id = input("Enter Patient ID : ")
    found = False
    for patient in patient_list:
        if patient[0] == patient_id:
            patient_list.remove(patient)
            print("Patient Discharged Successfully")
            found = True
            break
    if found == False:
        print("Patient Not Found")

def hospital_report():
    print("Hospital Report")
    print("Total Patients :", len(patient_list))
    print("Total Doctors :", len(doctor_list))
    print("Total Appointments :", len(appointment_list))
    print("Total Bills :", len(bill_list))

while True:

    print("HOSPITAL MANAGEMENT SYSTEM")
    print("1. Admin Login")
    print("2. Existing Patient Login")
    print("3. New Patient Registration")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        print("----- ADMIN LOGIN -----")

        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username == "admin" and password == "admin123":

            print("Login Successful")

            while True:

                print()
                print("========== ADMIN MENU ==========")
                print("1. Add Patient")
                print("2. View Patient")
                print("3. Search Patient")
                print("4. Update Patient")
                print("5. Delete Patient")
                print("6. Add Doctor")
                print("7. View Doctor")
                print("8. Search Doctor")
                print("9. Update Doctor")
                print("10. Delete Doctor")
                print("11. View All Appointments")
                print("12. Cancel Appointment")
                print("13. Generate Bill")
                print("14. Discharge Patient")
                print("15. Hospital Report")
                print("16. Logout")

                admin_choice = int(input("Enter Your Choice: "))
                
                if admin_choice == 1:
                    add_patient()
                
                elif admin_choice == 2:
                    view_patient()
                
                elif admin_choice == 3:
                    search_patient()
                
                elif admin_choice == 4:
                    update_patient()
                
                elif admin_choice == 5:
                    delete_patient()
                
                elif admin_choice == 6:
                    add_doctor()

                elif admin_choice == 7:
                    view_doctor()

                elif admin_choice == 8:
                    search_doctor()

                elif admin_choice == 9:
                    update_doctor()

                elif admin_choice == 10:
                    delete_doctor()
                
                elif admin_choice == 11:
                    view_all_appointments()
                
                elif admin_choice == 12:
                    cancel_appointment()
                
                elif admin_choice == 13:
                    generate_bill()
                
                elif admin_choice == 14:
                    discharge_patient()
                
                elif admin_choice == 15:
                    hospital_report()
                
                elif admin_choice == 16:
                    print("Logged Out Successfully")
                    break
                
                else:
                    print("Invalid Choice")
                
        else:
            print("Invalid Username or Password")

    elif choice == 2:
        patient_login()

    elif choice == 3:
        new_patient_registration()

    elif choice == 4:
        print("Thank You")
        break