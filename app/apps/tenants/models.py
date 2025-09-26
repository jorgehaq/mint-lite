from pydantic import BaseModel, field_validator

class TenantCreate(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        # simple slug-like constraint
        if not v or any(c for c in v if not (c.isalnum() or c in "-_")):
            raise ValueError("name must be alphanumeric with -/_")
        return v.lower()