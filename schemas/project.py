from pydantic import BaseModel

class Project(BaseModel):
    name: str
    organization_id: int
    description: str | None = None
    id: int | None = None

class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    organization_id: int | None = None
