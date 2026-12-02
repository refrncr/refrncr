"""Supported integration surface for applications embedding refrncr Community."""

from refrncr.app import ServiceWrappers, create_application, create_community_services
from refrncr.authorization import ResourceTypeRegistry
from refrncr.cli import (
    CliError,
    CreateAdminConfiguration,
    create_initial_admin,
    prepare_database,
)
from refrncr.errors import AuthorizationError, ConflictError, NotFoundError, ValidationError
from refrncr.identity import UserServiceContract
from refrncr.operational import database_is_ready, expected_database_revision
from refrncr.persistence.database import create_database_engine, create_session_factory

from .administrators import (
    create_initial_pending_administrator,
    recover_administrator_password,
)
from .credentials import (
    activate_pending_credential,
    create_pending_user,
    reset_credential,
)

__all__ = (
    "AuthorizationError",
    "CliError",
    "ConflictError",
    "CreateAdminConfiguration",
    "NotFoundError",
    "ResourceTypeRegistry",
    "ServiceWrappers",
    "UserServiceContract",
    "ValidationError",
    "activate_pending_credential",
    "create_application",
    "create_community_services",
    "create_database_engine",
    "create_initial_admin",
    "create_initial_pending_administrator",
    "create_pending_user",
    "create_session_factory",
    "database_is_ready",
    "expected_database_revision",
    "prepare_database",
    "recover_administrator_password",
    "reset_credential",
)
