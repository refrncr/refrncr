"""Provider-neutral contracts for embedding Community identity services."""

from __future__ import annotations

from typing import Protocol

from refrncr.ports import OrganisationRecord, UserRecord


class UserServiceContract(Protocol):
    """Public user lifecycle used by Community and approved integrator wrappers.

    The contract contains installation-local identities only. It deliberately has
    no tenant, identity-provider, routing, or Cloud persistence concepts; an
    integrator can correlate the returned stable user ID outside Community.
    """

    def bootstrap_organisation(self) -> OrganisationRecord: ...

    def create_initial_admin(self, email: str, display_name: str, password: str) -> UserRecord: ...

    def create_initial_pending_admin(self, email: str, display_name: str) -> UserRecord: ...

    def has_users(self) -> bool: ...

    def create_user(
        self,
        actor_id: str,
        email: str,
        display_name: str,
        password: str,
        role: str = "user",
    ) -> UserRecord: ...

    def create_pending_user(
        self, actor_id: str, email: str, display_name: str, role: str = "user"
    ) -> UserRecord: ...

    def create_pending_user_for_integration(
        self, email: str, display_name: str, role: str = "user"
    ) -> UserRecord: ...

    def activate_pending_credential(self, user_id: str, password: str) -> UserRecord: ...

    def reset_credential(self, user_id: str, password: str) -> UserRecord: ...

    def change_email(self, actor_id: str, target_id: str, email: str) -> UserRecord: ...

    def disable_user(self, actor_id: str, target_id: str) -> UserRecord: ...

    def enable_user(self, actor_id: str, target_id: str) -> UserRecord: ...

    def delete_user(self, actor_id: str, target_id: str) -> UserRecord: ...

    def list_users(self, actor_id: str) -> list[UserRecord]: ...

    def recover_administrator_password(self, email: str, password: str) -> UserRecord: ...

    def update_theme_preference(self, actor_id: str, theme_preference: str) -> UserRecord: ...
