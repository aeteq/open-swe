"""Merge the fork's head with upstream's 0121 and 0122 heads into one head."""

revision = "8c2f6a1d9b57"
down_revision = ("7e3b9a1c52d4", "d5fba4a96729", "174f495f6207")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    raise NotImplementedError
