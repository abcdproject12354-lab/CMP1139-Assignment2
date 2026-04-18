class Appointment:
    def __init__(self, pet, time):
        self.pet = pet
        pet.add_appointment(self)
        self.time = time
        self.notes = []

    def attend_appointment(self):
        print("Enter pet weight: ")
        note = input()
        self.notes.append(f"weight= {note}")

        print("Enter health notes: ")
        note = input()
        self.notes.append(note)

    def get_notes(self):
        return self.notes


# 🔷 Base Decorator
class AppointmentDecorator:
    def __init__(self, appointment):
        self.appointment = appointment

    def attend_appointment(self):
        self.appointment.attend_appointment()

    def get_notes(self):
        return self.appointment.get_notes()

    # 🔥 VERY IMPORTANT FIX
    def get_base_appointment(self):
        obj = self.appointment
        while isinstance(obj, AppointmentDecorator):
            obj = obj.appointment
        return obj


# 🔷 Vaccination Decorator
class VaccinationDecorator(AppointmentDecorator):
    def attend_appointment(self):
        super().attend_appointment()
        print("Enter vaccination:")
        v = input()

        base = self.get_base_appointment()
        base.notes.append(f"vaccination={v}")


# 🔷 Surgery Decorator
class SurgeryDecorator(AppointmentDecorator):
    def attend_appointment(self):
        super().attend_appointment()
        print("Enter surgery notes:")
        s = input()

        base = self.get_base_appointment()
        base.notes.append(f"surgery notes={s}")