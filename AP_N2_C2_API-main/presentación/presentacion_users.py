"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user,
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        id_user = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if 1 <= id_user <= 10:
            return id_user
        print('El ID del usuario debe estar entre 1 y 10.')


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    address = user.get('address') if isinstance(user.get('address'), dict) else {}
    company = user.get('company') if isinstance(user.get('company'), dict) else {}

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = [
        'Id',
        'Nombre',
        'Usuario',
        'Correo',
        'Teléfono',
        'Sitio Web',
        'Ciudad',
        'Empresa',
    ]
    tabla_user.add_row([
        user['id'],
        user['name'],
        user['username'],
        user['email'],
        user['phone'],
        user.get('website', ''),
        address.get('city', ''),
        company.get('name', ''),
    ])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    name = input('Nombre completo: ')
    username = input('Nombre de usuario: ')
    email = input('Correo electrónico: ')
    phone = input('Teléfono: ')
    website = input('Sitio web: ')

    post_users(name, username, email, phone, website)


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_user = _solicitar_id_user()
    name = input('Nuevo nombre completo: ')
    username = input('Nuevo nombre de usuario: ')
    email = input('Nuevo correo electrónico: ')
    phone = input('Nuevo teléfono: ')
    website = input('Nuevo sitio web: ')

    update_user(id_user, name, username, email, phone, website)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_user = _solicitar_entero('Ingrese ID del usuario: ')
    delete_user(id_user)