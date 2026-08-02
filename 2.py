from pydantic import BaseModel
from typing import List,Dict,Optional
class patient(BaseModel):
    name :str
    age :int
    weight:float
    married:bool
    allergies: Optional[list[str]]=None
    contact_details:dict[str,str]

# def insert_patient_data(patient:patient):
#     print(patient.name)
#     print(patient.age)
#     print('inserted')
def update_patient_data(patient:patient):
     print(patient.name)
     print(patient.age)
     print('updated')

patient_info={'name':'ali','age':30,'weight':78.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'gmail':'abc@gmail.com','contact':'123456'}}

patient1=patient(**patient_info)

update_patient_data(patient1)