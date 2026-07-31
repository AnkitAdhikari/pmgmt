from pydantic import BaseModel, ConfigDict

class OrganizationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    description: str | None = None

class OrganizationUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str | None = None
    description: str | None = None
