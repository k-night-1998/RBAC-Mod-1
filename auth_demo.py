users = {
    "alice": "admin",
    "bob": "user"
}

username = "alice"

if username in users:
    role = users[username]
    print(f"Login successful: {username} ({role})")
else:
    print("Login failed.")
    exit()

def admin_panel(role):
    if role == "admin":
        print("Admin Panel Access Granted")
    else:
        print("Access Denied: Admin role required")

def user_dashboard(role):
    if role == "user":
        print("User Dashboard Access Granted")
    else:
        print("Access Denied: User role required")

admin_panel(role)
user_dashboard(role)