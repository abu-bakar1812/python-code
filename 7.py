from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.bmi)
    print('updated')


patient_info = {
    'name': 'ali',
    'email': 'abc@gmail.com',
    'age': 30,
    'weight': 78.2,
    'height': 1.75,   # added: was missing
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'gmail': 'abc@gmail.com', 'contact': '123456'}
}

patient1 = Patient(**patient_info)
update_patient_data(patient1)