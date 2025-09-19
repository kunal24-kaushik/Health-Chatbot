import datetime

database = {
    "fever": {"disease": "Flu", "cure": "Take rest, stay hydrated, and use fever-reducing medicine.", "precautions": "Avoid cold drinks, wear warm clothes.", "medicine": "Paracetamol"},
    "cough": {"disease": "Cold", "cure": "Drink warm fluids, rest, and take cough syrup.", "precautions": "Avoid dust and cold environments.", "medicine": "Benadryl Syrup"},
    "headache": {"disease": "Migraine", "cure": "Avoid bright lights, take pain relievers, and rest.", "precautions": "Maintain a regular sleep schedule, avoid stress.", "medicine": "Ibuprofen"},
    "stomach pain": {"disease": "Indigestion", "cure": "Drink warm water, avoid spicy food, and take antacids.", "precautions": "Eat smaller meals, avoid oily foods.", "medicine": "Antacid Tablets"}
}

appointments = []

def book_appointment(name, date, time, symptoms):
    appointment = {
        "name": name,
        "date": date,
        "time": time,
        "symptoms": symptoms
    }
    appointments.append(appointment)
    print("Appointment booked successfully!")

def check_disease(symptoms):
    possible_diseases = []
    for symptom in symptoms:
        if symptom in database:
            possible_diseases.append((database[symptom]["disease"], database[symptom]["cure"], database[symptom]["precautions"], database[symptom]["medicine"]))
    return possible_diseases

def health_chatbot():
    print("Welcome to Health Chatbot!")
    while True:
        print("\n1. Book Appointment")
        print("2. Check Disease, Cure, Precautions & Medicine")
        print("3. View Appointments")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            date = input("Enter appointment date (YYYY-MM-DD): ")
            time = input("Enter appointment time (HH:MM): ")
            symptoms = input("Enter symptoms (comma-separated): ").split(",")
            symptoms = [s.strip().lower() for s in symptoms]
            book_appointment(name, date, time, symptoms)
        
        elif choice == "2":
            symptoms = input("Enter symptoms (comma-separated): ").split(",")
            symptoms = [s.strip().lower() for s in symptoms]
            result = check_disease(symptoms)
            if result:
                for disease, cure, precautions, medicine in result:
                    print(f"\nPossible Disease: {disease}\nSuggested Cure: {cure}\nPrecautions: {precautions}\nRecommended Medicine: {medicine}\n")
            else:
                print("No matching disease found. Consult a doctor.")
        
        elif choice == "3":
            if not appointments:
                print("No appointments booked yet.")
            else:
                print("\nBooked Appointments:")
                for app in appointments:
                    print(f"Name: {app['name']}, Date: {app['date']}, Time: {app['time']}, Symptoms: {', '.join(app['symptoms'])}")
        
        elif choice == "4":
            print("Thank you for using Health Chatbot. Stay healthy!")
            break
        else:
            print("Invalid choice! Try again.")

if _name_ == "_main_":
    health_chatbot()
 ek yeh bhi hai
