"""Credential lifecycle operations for trusted embedding applications."""

from sqlalchemy.orm import Session, sessionmaker

from refrncr.app import create_community_services
from refrncr.authorization import ResourceTypeRegistry


def create_pending_user(
    session_factory: sessionmaker[Session],
    email: str,
    display_name: str,
    role: str = "user",
) -> str:
    services = create_community_services(session_factory, ResourceTypeRegistry())
    return services.users.create_pending_user_for_integration(email, display_name, role).id


def activate_pending_credential(
    session_factory: sessionmaker[Session], user_id: str, password: str
) -> None:
    services = create_community_services(session_factory, ResourceTypeRegistry())
    services.users.activate_pending_credential(user_id, password)


def reset_credential(session_factory: sessionmaker[Session], user_id: str, password: str) -> None:
    services = create_community_services(session_factory, ResourceTypeRegistry())
    services.users.reset_credential(user_id, password)
