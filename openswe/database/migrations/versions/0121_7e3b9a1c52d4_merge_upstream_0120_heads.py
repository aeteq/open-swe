"""Merge the fork wake config point and upstream 0120 heads into one head."""

revision = "7e3b9a1c52d4"
down_revision = ("4838bb34b92a", "cc031fa211b3", "5d7a2c9e41b3")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    raise NotImplementedError
