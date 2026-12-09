# =============================================================================
# Digital Patient Records Management System
# MedTech Solutions - Junior Software Developer
# =============================================================================

import datetime
import os

# =============================================================================
# OBJECT-ORIENTED PROGRAMMING (OOP) - Classes
# =============================================================================

class Patient:
    """Represents a patient with personal and medical information."""

    def __init__(self, patient_id, full_name, age, gender, contact, medical_history):
        self.patient_id = patient_id
        self.full_name = full_name
        self.age = age
        self.gender = gender
        self.contact = contact
        self.medical_history = medical_history
        self.appointments = []

    def display(self):
        """Display full patient information."""
        print("\n" + "=" * 50)
        print(f"  Patient ID     : {self.patient_id}")
        print(f"  Full Name      : {self.full_name}")
        print(f"  Age            : {self.age}")
        print(f"  Gender         : {self.gender}")
        print(f"  Contact        : {self.contact}")
        print(f"  Medical History: {self.medical_history}")
        if self.appointments:
            print(f"  Appointments   : {', '.join(self.appointments)}")
        else:
            print(f"  Appointments   : None scheduled")
        print("=" * 50)

    def to_summary(self):
        """Return a short summary string."""
        return f"[{self.patient_id}] {self.full_name} | Age: {self.age} | {self.gender}"


class Appointment:
    """Represents a scheduled appointment for a patient."""

    def __init__(self, patient_id, date, reason):
        self.patient_id = patient_id
        self.date = date
        self.reason = reason
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def display(self):
        print(f"  Appointment -> Patient ID: {self.patient_id} | Date: {self.date} | Reason: {self.reason}")


class Clinic:
    """Manages all patients and appointments in the clinic."""

    def __init__(self, clinic_name):
        self.clinic_name = clinic_name
        self.patients = {}        # patient_id -> Patient object
        self.appointments = []    # list of Appointment objects
        self.action_log = []      # audit log
        self._next_id = 1

    def _generate_id(self):
        """Generate a unique patient ID."""
        pid = f"P{self._next_id:03d}"
        self._next_id += 1
        return pid

    def _log(self, action):
        """Log an action with a timestamp."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] {action}"
        self.action_log.append(entry)

    def add_patient(self, full_name, age, gender, contact, medical_history):
        """Add a new patient record."""
        patient_id = self._generate_id()
        new_patient = Patient(patient_id, full_name, age, gender, contact, medical_history)
        self.patients[patient_id] = new_patient
        self._log(f"Added patient: {patient_id} - {full_name}")
        print(f"\n  Patient '{full_name}' added successfully with ID: {patient_id}")
        return patient_id

    def update_patient(self, patient_id, field, new_value):
        """Update a specific field of a patient record."""
        if patient_id not in self.patients:
            print(f"\n  Error: Patient ID '{patient_id}' not found.")
            return False
        patient = self.patients[patient_id]
        if field == "full_name":
            patient.full_name = new_value
        elif field == "age":
            patient.age = new_value
        elif field == "gender":
            patient.gender = new_value
        elif field == "contact":
            patient.contact = new_value
        elif field == "medical_history":
            patient.medical_history = new_value
        else:
            print(f"\n  Error: Unknown field '{field}'.")
            return False
        self._log(f"Updated patient {patient_id}: {field} changed to '{new_value}'")
        print(f"\n  Patient {patient_id} updated successfully.")
        return True

    def delete_patient(self, patient_id):
        """Delete a patient record."""
        if patient_id not in self.patients:
            print(f"\n  Error: Patient ID '{patient_id}' not found.")
            return False
        name = self.patients[patient_id].full_name
        del self.patients[patient_id]
        self._log(f"Deleted patient: {patient_id} - {name}")
        print(f"\n  Patient '{name}' (ID: {patient_id}) deleted successfully.")
        return True

    def search_patient(self, keyword):
        """Search patients by name or ID."""
        results = []
        keyword_lower = keyword.lower()
        for pid, patient in self.patients.items():
            if keyword_lower in patient.full_name.lower() or keyword_lower == pid.lower():
                results.append(patient)
        return results

    def schedule_appointment(self, patient_id, date, reason):
        """Schedule an appointment for a patient."""
        if patient_id not in self.patients:
            print(f"\n  Error: Patient ID '{patient_id}' not found.")
            return False
        appt = Appointment(patient_id, date, reason)
        self.appointments.append(appt)
        self.patients[patient_id].appointments.append(f"{date} ({reason})")
        self._log(f"Appointment scheduled for {patient_id} on {date} - {reason}")
        print(f"\n  Appointment scheduled for {self.patients[patient_id].full_name} on {date}.")
        return True

    def view_all_patients(self):
        """Display all patients."""
        if not self.patients:
            print("\n  No patients on record.")
            return
        print(f"\n  === All Patients in {self.clinic_name} ===")
        for patient in self.patients.values():
            print("  " + patient.to_summary())

    def view_log(self):
        """Display the action log."""
        print("\n  === System Action Log ===")
        if not self.action_log:
            print("  No actions recorded.")
        for entry in self.action_log:
            print("  " + entry)


# =============================================================================
# PROCEDURAL PROGRAMMING - Standalone Functions
# =============================================================================

def validate_age(age_str):
    """Validate that age is a positive integer."""
    try:
        age = int(age_str)
        if age <= 0 or age > 130:
            return None
        return age
    except ValueError:
        return None


def validate_gender(gender_str):
    """Validate gender input."""
    gender = gender_str.strip().capitalize()
    if gender in ["Male", "Female", "Other"]:
        return gender
    return None


def validate_date(date_str):
    """Validate date format YYYY-MM-DD."""
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        return None


def get_patient_input():
    """Collect and validate patient input from the user."""
    print("\n  --- Enter Patient Details ---")

    full_name = input("  Full Name      : ").strip()
    if not full_name:
        print("  Error: Name cannot be empty.")
        return None

    age_input = input("  Age            : ").strip()
    age = validate_age(age_input)
    if age is None:
        print("  Error: Invalid age. Must be a number between 1 and 130.")
        return None

    gender_input = input("  Gender (Male/Female/Other): ").strip()
    gender = validate_gender(gender_input)
    if gender is None:
        print("  Error: Gender must be Male, Female, or Other.")
        return None

    contact = input("  Contact Number : ").strip()
    if not contact:
        print("  Error: Contact cannot be empty.")
        return None

    medical_history = input("  Medical History: ").strip()
    if not medical_history:
        medical_history = "No history provided"

    return full_name, age, gender, contact, medical_history


# =============================================================================
# EVENT-DRIVEN PROGRAMMING - Menu & Event Handlers
# =============================================================================

def handle_add_patient(clinic):
    """Event handler: Add a new patient."""
    data = get_patient_input()
    if data:
        full_name, age, gender, contact, medical_history = data
        clinic.add_patient(full_name, age, gender, contact, medical_history)


def handle_update_patient(clinic):
    """Event handler: Update an existing patient."""
    patient_id = input("\n  Enter Patient ID to update: ").strip().upper()
    print("  Fields: full_name, age, gender, contact, medical_history")
    field = input("  Field to update: ").strip().lower()
    new_value = input("  New value: ").strip()
    if field == "age":
        new_value = validate_age(new_value)
        if new_value is None:
            print("  Error: Invalid age.")
            return
    clinic.update_patient(patient_id, field, new_value)


def handle_delete_patient(clinic):
    """Event handler: Delete a patient."""
    patient_id = input("\n  Enter Patient ID to delete: ").strip().upper()
    confirm = input(f"  Confirm deletion of {patient_id}? (yes/no): ").strip().lower()
    if confirm == "yes":
        clinic.delete_patient(patient_id)
    else:
        print("  Deletion cancelled.")


def handle_search_patient(clinic):
    """Event handler: Search for a patient."""
    keyword = input("\n  Enter name or ID to search: ").strip()
    results = clinic.search_patient(keyword)
    if results:
        print(f"\n  Found {len(results)} result(s):")
        for patient in results:
            patient.display()
    else:
        print("  No matching patients found.")


def handle_schedule_appointment(clinic):
    """Event handler: Schedule an appointment."""
    patient_id = input("\n  Enter Patient ID: ").strip().upper()
    date_input = input("  Appointment Date (YYYY-MM-DD): ").strip()
    date = validate_date(date_input)
    if date is None:
        print("  Error: Invalid date format. Use YYYY-MM-DD.")
        return
    reason = input("  Reason for visit: ").strip()
    if not reason:
        print("  Error: Reason cannot be empty.")
        return
    clinic.schedule_appointment(patient_id, date, reason)


def handle_view_all(clinic):
    """Event handler: View all patients."""
    clinic.view_all_patients()


def handle_view_log(clinic):
    """Event handler: View action log."""
    clinic.view_log()


def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("   MedTech Solutions - Patient Records System")
    print("=" * 50)
    print("  [1] Add New Patient")
    print("  [2] Update Patient Record")
    print("  [3] Delete Patient Record")
    print("  [4] Search Patient")
    print("  [5] View All Patients")
    print("  [6] Schedule Appointment")
    print("  [7] View Action Log")
    print("  [0] Exit")
    print("=" * 50)


def run_system():
    """Main event loop - drives the entire application."""
    clinic = Clinic("MedTech Clinic")

    # Pre-load sample data for demonstration
    clinic.add_patient("Ahmed Al-Masri", 34, "Male", "0791234567", "Diabetes Type 2")
    clinic.add_patient("Sara Nour", 28, "Female", "0799876543", "Hypertension")
    clinic.add_patient("Khalid Hasan", 45, "Male", "0795551234", "No significant history")
    clinic.schedule_appointment("P001", "2026-06-10", "Regular checkup")
    clinic.schedule_appointment("P002", "2026-06-12", "Blood pressure monitoring")

    # Event-driven menu loop
    event_handlers = {
        "1": handle_add_patient,
        "2": handle_update_patient,
        "3": handle_delete_patient,
        "4": handle_search_patient,
        "5": handle_view_all,
        "6": handle_schedule_appointment,
        "7": handle_view_log,
    }

    while True:
        display_menu()
        choice = input("  Select an option: ").strip()

        if choice == "0":
            print("\n  Exiting MedTech Patient Records System. Goodbye.\n")
            break
        elif choice in event_handlers:
            event_handlers[choice](clinic)  # Trigger the appropriate event handler
        else:
            print("\n  Invalid option. Please select a number from the menu.")

    return clinic


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    run_system()
