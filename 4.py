from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]

    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        valid_domains = ['hdfc.com', 'icic.com']
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('not a valid domain')
            return Value


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('updated')


patient_info = {
    'name': 'ali',
    'email': 'abc@hdfc.com',   # fixed: domain must be hdfc.com or icic.com
    'age': 30,
    'weight': 78.2,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'gmail': 'abc@gmail.com', 'contact': '123456'}
}

patient1 = Patient(**patient_info)
update_patient_data(patient1)