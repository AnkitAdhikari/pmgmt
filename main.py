from fastapi import FastAPI, Response,status
from sqlmodel import SQLModel

from database import SessionDep, engine
from models.Organization import Organization as OrganizationTable
from models.Project import Project as ProjectTable
from schemas.project import Project, ProjectUpdate
from storage.UserStorage import UserStorage
from storage.TasksStorage import TasksStorage
from storage.ProjectStorage import ProjectStorage
from storage.OrganizationStorage import OrganizationStorage
from schemas.organization import OrganizationCreate, OrganizationUpdate
from schemas.tasks import Task, TaskUpdate
from schemas.user import User

organization_storage = OrganizationStorage()
project_storage = ProjectStorage()
task_storage = TasksStorage()
user_storage = UserStorage()
app = FastAPI()


# Only creates tables registered in SQLModel.metadata, so every table=True model must be
# imported above this line.
SQLModel.metadata.create_all(engine)




@app.get("/")
async def home():
    return {"message": "Hello World"}

# organizations
@app.get("/organizations", status_code=status.HTTP_200_OK)
def get_organizations(session: SessionDep):
    return {"message": "Organizations", "data": organization_storage.get_organizations(session)}

@app.post("/organizations", status_code=status.HTTP_201_CREATED)
def create_organization(organization: OrganizationCreate, session: SessionDep):
    new_organization = organization_storage.add_organization(
        session,
        OrganizationTable(name=organization.name, description=organization.description),
    )
    return {"message": "Organization created", "data": new_organization}

@app.get("/organizations/{organization_id}", status_code=status.HTTP_200_OK)
def get_organization(organization_id: int, session: SessionDep, response: Response):
    organization = organization_storage.get_organization(session, organization_id)
    if organization:
        return {"message": "Organization", "data": organization}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Organization not found", "data": None}

@app.patch("/organizations/{organization_id}", status_code=status.HTTP_200_OK)
def update_organization(organization_id: int, organization: OrganizationUpdate, session: SessionDep, response: Response):
    organization_to_update = organization_storage.update_organization(session, organization_id, organization)
    if organization_to_update:
        return {"message": "Organization updated", "data": organization_to_update}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Organization not found", "data": None}

@app.delete("/organizations/{organization_id}")
def delete_organization(organization_id: int, session: SessionDep, response: Response):
    organization_to_delete = organization_storage.delete_organization(session, organization_id)
    if organization_to_delete:
        return {"message": "Organization deleted", "data": None}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Organization not found", "data": None}

# projects
@app.get("/projects", status_code=status.HTTP_200_OK)
async def get_projects():
    return {"message": "Projects", "data": project_storage.get_projects()}

@app.post("/projects", status_code=status.HTTP_201_CREATED)
def create_project(project: Project, session: SessionDep, response: Response):
    # reject if organization_id does not exist
    if organization_storage.get_organization(session, project.organization_id) is None:
        print(f"organization_id {project.organization_id} does not exist")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"Organization with id {project.organization_id} does not exist", "data": None}
    # reject if project with the project id already exists
    if project_storage.get_project(project.id) is not None:
        print(f"project with id {project.id} already exists")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"Project with id {project.id} already exists", "data": None}
    new_project = project_storage.add_project(project)
    return {"message": "Project created", "data": new_project}

@app.get("/projects/{project_id}", status_code=status.HTTP_200_OK)
async def get_project(project_id: int, response: Response):
    project = project_storage.get_project(project_id)
    if project:
        return {"message": "Project", "data": project}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Project not found", "data": None}

@app.patch("/projects/{project_id}", status_code=status.HTTP_200_OK)
def update_project(project_id: int, project: ProjectUpdate, session: SessionDep, response: Response):
    # reject when project doesn't exist or project for the organization doesn't exist
    if project_storage.get_project(project_id) is None or organization_storage.get_organization(session, project.organization_id) is None:
        print(f"project with id {project_id} does not exist or organization with id {project.organization_id} does not exist")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"Project with id {project_id} does not exist or organization with id {project.organization_id} does not exist", "data": None}
    
    project_to_update = project_storage.update_project(project_id, project)
    if project_to_update:
        return {"message": "Project updated", "data": project}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Project not found", "data": None}

@app.delete("/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(project_id: int, response: Response):
    project_to_delete = project_storage.delete_project(project_id)
    if project_to_delete:
        return {"message": "Project deleted", "data": None}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Project not found", "data": None}

# tasks
@app.get("/tasks", status_code=status.HTTP_200_OK)
async def get_tasks():
    return {"message": "Tasks", "data": task_storage.get_tasks()}

@app.get("/tasks/{task_id}", status_code=status.HTTP_200_OK)
async def get_task(task_id: int, response: Response):
    task = task_storage.get_task(task_id)
    if task:
        return {"message": "Task", "data": task}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Task not found", "data": None}

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(task: Task, response: Response):
    # reject if project_id does not exist
    if project_storage.get_project(task.project_id) is None:
        print(f"project_id {task.project_id} does not exist")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"Project with id {task.project_id} does not exist", "data": None}
    # reject if task with the task id already exists
    if task_storage.get_task(task.id) is not None:
        print(f"task with id {task.id} already exists")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"Task with id {task.id} already exists", "data": None}
    new_task = task_storage.add_task(task)
    return {"message": "Task created", "data": new_task}

@app.patch("/tasks/{task_id}", status_code=status.HTTP_200_OK)
async def update_task(task_id: int, task: TaskUpdate, response: Response):
    # reject when task doesn't exist or project for the task doesn't exist
    if task_storage.get_task(task_id) is None or project_storage.get_project(task.project_id) is None:
        print(f"task with id {task_id} does not exist or project with id {task.project_id} does not exist")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"Task with id {task_id} does not exist or project with id {task.project_id} does not exist", "data": None}
    
    # reject when user is not available to assign the task
    for user_id in task.assigned_to:
        if user_storage.get_user(user_id) is None:
            print(f"user with id {user_id} is not available to assign the task")
            response.status_code = status.HTTP_400_BAD_REQUEST
            return {"message": f"User with id {user_id} is not available to assign the task", "data": None}

    task_to_update = task_storage.update_task(task_id, task)
    if task_to_update:
        return {"message": "Task updated", "data": task}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Task not found", "data": None}

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, response: Response):
    task_to_delete = task_storage.delete_task(task_id)
    if task_to_delete:
        return {"message": "Task deleted", "data": None}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Task not found", "data": None}

# users
@app.get("/users", status_code=status.HTTP_200_OK)
async def get_users():
    return {"message": "Users", "data": user_storage.get_users()}

@app.get("/users/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(user_id: int, response: Response):
    user = user_storage.get_user(user_id)
    if user:
        return {"message": "User", "data": user}
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "User not found", "data": None}

@app.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user(user: User, response: Response):
    # reject if user with the user id already exists
    if user_storage.get_user(user.id) is not None:
        print(f"user with id {user.id} already exists")
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"message": f"User with id {user.id} already exists", "data": None}
    new_user = user_storage.add_user(user)
    return {"message": "User created", "data": new_user}

# no user update for now
# no delete for user too for now