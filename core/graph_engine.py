def route_intent(user_input):
    """
    Motor de enrutamiento de intenciones simulado para pruebas y ejecución limpia.
    """
    if not user_input:
        return {"status": "EMPTY"}
    return {"status": "DIRECT_ROUTE", "command": "status", "subcommand": "", "args": ""}
