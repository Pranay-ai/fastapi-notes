# app/schemas/auth.py
from pydantic import BaseModel, EmailStr, Field , field_validator

class UserCreate(BaseModel):
    email: EmailStr = Field(min_length=5)
    password: str = Field(min_length=6)

    @field_validator('password')
    def validate_password_complexity(cls, value):
        # A list to store error messages if any rules are violated
        errors = []

        # Check for at least one uppercase letter
        if not any(char.isupper() for char in value):
            errors.append("Password must contain at least one uppercase letter.")

        # Check for at least one lowercase letter
        if not any(char.islower() for char in value):
            errors.append("Password must contain at least one lowercase letter.")

        # Check for at least one digit
        if not any(char.isdigit() for char in value):
            errors.append("Password must contain at least one digit.")

        # Check for at least one special character
        special_chars = "!@#$%^&*()_+-=[]{}|;':,.<>/?`~"
        if not any(char in special_chars for char in value):
            errors.append("Password must contain at least one special character.")

        # If there are any errors, raise a ValueError with a combined message
        if errors:
            raise ValueError(" ".join(errors))
            
        return value

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    email: EmailStr

    model_config = {"from_attributes": True}

class ChangePassword(BaseModel):
    current_password: str = Field(..., min_length=6)
    new_password: str = Field(..., min_length=6)
