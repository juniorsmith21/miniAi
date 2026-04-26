def require_auth(func):
    def wrappert(user):
        if user.lower() == "admin":
            return func(user)
        else:
            return "Acceso denegado"
    return wrappert   


@require_auth
def admin_dashboard(user):
    return f"Bienvenido al panel {user}"



print(admin_dashboard("admin"))   
print(admin_dashboard("juan"))