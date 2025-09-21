from database import get_db_connection

def list_users():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, role, created_at FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

if __name__ == "__main__":
    users = list_users()
    print("Users in DB:")
    for user in users:
        print(f"ID: {user[0]}, Email: {user[1]}, Role: {user[2]}, Created At: {user[3]}")
