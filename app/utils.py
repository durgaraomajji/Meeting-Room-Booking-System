def is_admin(user):
    return user.get("role") == "Admin"


def is_employee(user):
    return user.get("role") == "Employee"