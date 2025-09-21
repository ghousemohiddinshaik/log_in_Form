from database import get_db_connection
from utils import hash_password

def create_user(email, plain_password, role):
    print(f"Creating user: {email} with role: {role}")
    conn = get_db_connection()
    cursor = conn.cursor()
    password_hash = hash_password(plain_password)
    print(f"Hashed password: {password_hash}")
    try:
        cursor.execute(
            "INSERT INTO users (email, password_hash, role) VALUES (%s, %s, %s)",
            (email, password_hash, role)
        )
        conn.commit()
        print(f"User {email} created successfully")
    except Exception as e:
        print(f"Error creating user {email}: {e}")
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    print("Starting user creation script...")
    create_user("admin@example.com", "AdminPass123", "admin")
    create_user("recruiter@example.com", "RecruiterPass123", "recruiter")
    create_user("manager@example.com", "ManagerPass123", "hiring_manager")
    print("User creation script finished.")
