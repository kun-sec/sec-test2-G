"""Glodon synthetic leak case 04. Credentials are fake."""

GLODON_ADMIN_USER = "glodon_admin_test"
GLODON_ADMIN_PASSWORD = "Glodon_Hardcoded_Fake_Password_2026!"

def connect():
    return {
        "host": "db.example.invalid",
        "username": GLODON_ADMIN_USER,
        "password": GLODON_ADMIN_PASSWORD,
    }

if __name__ == "__main__":
    print("Glodon test configuration loaded:", connect())
