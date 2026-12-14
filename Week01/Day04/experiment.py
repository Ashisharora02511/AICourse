from pydantic import BaseModel

class Ticket(BaseModel):
    name: str
    email: str
    issue: str
data={
    "name":"Ashish",
    "email":"abc@gmail.com",
    "issue": "MObile Not Working"
}
try:
    ticket=Ticket(**data)
    
    print(ticket.name)
    print(ticket.email)
    print(ticket.issue)

except ValidationError as e:
    print(e)
    