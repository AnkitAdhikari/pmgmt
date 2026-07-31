# create organization storage
from datetime import datetime

from sqlmodel import Session, select

from models.Organization import Organization
from schemas.organization import OrganizationUpdate


class OrganizationStorage:
    def add_organization(
        self, session: Session, organization: Organization
    ) -> Organization:
        session.add(organization)
        session.commit()
        session.refresh(organization)
        return organization

    def get_organizations(self, session: Session) -> list[Organization]:
        return list[Organization](session.exec(select(Organization)).all())

    def get_organization(
        self, session: Session, organization_id: int | None
    ) -> Organization | None:
        if organization_id is None:
            return None
        return session.get(Organization, organization_id)

    def update_organization(
        self, session: Session, organization_id: int, organization: OrganizationUpdate
    ) -> Organization | None:
        organization_to_update = self.get_organization(session, organization_id)
        if organization_to_update is None:
            return None
        # exclude_unset so fields the client omitted are left alone rather than nulled
        for field, value in organization.model_dump(exclude_unset=True).items():
            setattr(organization_to_update, field, value)
        organization_to_update.updated_at = datetime.now()
        session.add(organization_to_update)
        session.commit()
        session.refresh(organization_to_update)
        return organization_to_update

    def delete_organization(
        self, session: Session, organization_id: int
    ) -> Organization | None:
        organization = self.get_organization(session, organization_id)
        if organization is None:
            return None
        session.delete(organization)
        session.commit()
        return organization
