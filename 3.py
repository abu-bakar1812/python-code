#data validation
from pydantic import BaseModel,EmailStr,Field
from typing import List,Dict,Optional
class patient(BaseModel):
    name :str
    email:EmailStr
    age :int
    weight:float=Field(gt=0)
    married:bool
    #allergies: Optional[list[str]]=None
    contact_details:dict[str,str]

# def insert_patient_data(patient:patient):
#     print(patient.name)
#     print(patient.age)
#     print('inserted')
def update_patient_data(patient:patient):
     print(patient.name)
     print(patient.age)
     print('updated')

patient_info={'name':'ali', 'email': 'abc@gmail.com' ,   'age':30,'weight':78.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'contact':'123456'}}

patient1=patient(**patient_info)

update_patient_data(patient1)
#email str k sath any url likh do jb koi url lrna ho for example in schema linkidin_url:any url
#field means contraint that apply in schemaa with the help of field attach metadata 
#name:annotated[str,Field(max_length=50,d)]
#strict=true  annoted import typing m aygaa