from pydantic import BaseModel

class UserAccountRegisterRequestDTO(BaseModel):
    username: str
    password: str
    role: str
    
    class Config:
        from_attributes = True
        
class UserAccountLoginRequestDTO(BaseModel):
    username: str
    password: str
    
    class Config:
        from_attributes = True