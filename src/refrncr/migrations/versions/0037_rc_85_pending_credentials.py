"""Add pending credentials for invitation-based first access."""

import sqlalchemy as sa
from alembic import op

revision = "0037_rc_85"
down_revision = "0036_ref_349"
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    columns = {column["name"] for column in inspector.get_columns("users")}
    constraints = {
        constraint["name"]
        for constraint in inspector.get_check_constraints("users")
        if constraint["name"]
    }
    order = (
        "id",
        "email",
        "display_name",
        "password_hash",
        "credential_status",
        "role",
        "theme_preference",
        "is_active",
        "is_deleted",
        "created_at",
        "updated_at",
    )
    batch_options = {}
    if bind.dialect.name == "sqlite":
        batch_options = {"recreate": "always", "partial_reordering": (order,)}
    with op.batch_alter_table("users", **batch_options) as batch:
        batch.alter_column("password_hash", existing_type=sa.String(512), nullable=True)
        if "credential_status" not in columns:
            batch.add_column(
                sa.Column(
                    "credential_status",
                    sa.String(16),
                    nullable=False,
                    server_default="active",
                )
            )
        if "ck_users_credential_status" not in constraints:
            batch.create_check_constraint(
                "ck_users_credential_status",
                "credential_status IN ('pending', 'active')",
            )
        if "ck_users_pending_credential" not in constraints:
            batch.create_check_constraint(
                "ck_users_pending_credential",
                "(credential_status = 'pending' AND password_hash IS NULL AND NOT is_active) OR "
                "(credential_status = 'active' AND password_hash IS NOT NULL)",
            )


def downgrade():
    bind = op.get_bind()
    if bind.exec_driver_sql(
        "SELECT count(*) FROM users WHERE credential_status = 'pending'"
    ).scalar():
        raise RuntimeError("Pending credentials exist; restore a pre-upgrade backup")
    with op.batch_alter_table("users") as batch:
        batch.drop_constraint("ck_users_pending_credential", type_="check")
        batch.drop_constraint("ck_users_credential_status", type_="check")
        batch.drop_column("credential_status")
        batch.alter_column("password_hash", existing_type=sa.String(512), nullable=False)
