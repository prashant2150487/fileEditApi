import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "fileEdit.settings")
django.setup()

from django.db import connection


def drop_tables():
    tables = [
        "authentication_userprofile",
        "authentication_user",
        "authentication_user_groups",
        "authentication_user_user_permissions",  # New custom user tables if partially created
        "django_admin_log",
        "auth_group_permissions",
        "auth_user_groups",
        "auth_user_user_permissions",
        "auth_group",
        "auth_user",
        "auth_permission",
        "django_content_type",
        "django_migrations",
        "django_session",
    ]
    with connection.cursor() as cursor:
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
        for table in tables:
            try:
                cursor.execute(f"DROP TABLE IF EXISTS {table}")
                print(f"Dropped table {table}")
            except Exception as e:
                print(f"Error dropping {table}: {e}")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")


if __name__ == "__main__":
    drop_tables()
