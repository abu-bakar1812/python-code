#nested 
from pydantic import BaseModel
class adrres(BaseModel):
    city : str
    state :str
    pin :str
class patient(BaseModel):
    name :str
    gender:str
    age:int
    address:adrres

adrres_dict= {'city':'sahiwal','state':'haryan','pin':'1233'}  
addres1= adrres(**adrres_dict)      
patient_dict={'name':'ali','gender':'male','age':20,'address':addres1}
patient1=patient(**patient_dict)
print(patient1)
print(patient1.name)
print(patient1.address.city)