# create organization storage
from schemas.project import Project
from sqlmodel import Session, select


class ProjectStorage:

    def add_project(self, session: Session, project: Project):
        session.add(project)
        session.commit()
        session.refresh(project)
        return project

    def get_projects(self):
        return self.projects

    def get_project(self, project_id: int) -> Project | None:
        for project in self.projects:
            if project.id == project_id:
                return project
        return None

    def get_project_by_organization_id(self, organization_id: int) -> Project | None:
        for project in self.projects:
            if project.organization_id == organization_id:
                return project
        return None

    def update_project(self, project_id: int, project: Project):
        # use get_organization to get the organization
        project_to_update = self.get_project(project_id)
        if project_to_update:
            project_to_update.name = project.name
            project_to_update.description = project.description
            return project_to_update
        return None

    def delete_project(self, project_id: int):
        # use get_organization to get the organization
        project = self.get_project(project_id)
        if project:
            self.projects.remove(project)
            return project
        return None
