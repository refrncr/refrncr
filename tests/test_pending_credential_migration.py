from alembic import command
from sqlalchemy import inspect, text
from support import config_for


def test_pending_credential_upgrade_preserves_existing_users(database_audit_db):
    engine, _, _ = database_audit_db
    with engine.connect() as connection:
        config = config_for(connection)
        command.stamp(config, "head")
        command.downgrade(config, "0036_ref_349")
        connection.execute(
            text(
                "INSERT INTO organisations (id, created_at) VALUES ('community', CURRENT_TIMESTAMP)"
            )
        )
        connection.execute(
            text(
                "INSERT INTO users (id, email, display_name, password_hash, role, "
                "theme_preference, is_active, is_deleted, created_at, updated_at) VALUES "
                "('user-1', 'user@example.test', 'User', 'hash', 'user', 'system', "
                "true, false, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"
            )
        )
        connection.commit()

        command.upgrade(config, "0037_rc_85")

        row = connection.execute(
            text("SELECT password_hash, credential_status, is_active FROM users")
        ).one()
        assert row == ("hash", "active", True)
        columns = {column["name"]: column for column in inspect(connection).get_columns("users")}
        assert columns["password_hash"]["nullable"] is True
        assert columns["credential_status"]["nullable"] is False


def test_pending_credential_downgrade_refuses_pending_rows(database_audit_db):
    engine, _, _ = database_audit_db
    with engine.connect() as connection:
        config = config_for(connection)
        command.stamp(config, "head")
        connection.execute(
            text(
                "INSERT INTO organisations (id, created_at) VALUES ('community', CURRENT_TIMESTAMP)"
            )
        )
        connection.execute(
            text(
                "INSERT INTO users (id, email, display_name, password_hash, credential_status, "
                "role, theme_preference, is_active, is_deleted, created_at, updated_at) VALUES "
                "('pending-1', 'pending@example.test', 'Pending', NULL, 'pending', 'user', "
                "'system', false, false, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)"
            )
        )
        connection.commit()

        import pytest

        with pytest.raises(RuntimeError, match="Pending credentials exist"):
            command.downgrade(config, "0036_ref_349")
