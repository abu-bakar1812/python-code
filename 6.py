from pydantic import BaseModel, EmailStr, field_validator, model_validator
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
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @model_validator(mode='after')
    @classmethod
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('patient older than 60 must have emergency contact')
        return model


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('updated')


patient_info = {
    'name': 'ali',
    'email': 'abc@hdfc.com',
    'age': 30,
    'weight': 78.2,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'gmail': 'abc@gmail.com', 'contact': '123456'}
}

patient1 = Patient(**patient_info)
update_patient_data(patient1)