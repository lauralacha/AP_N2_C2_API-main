"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _extraer_ciudad(user):
    """Obtiene la ciudad desde address si está disponible."""
    address = user.get('address')
    if isinstance(address, dict):
        return address.get('city', '')
    return ''


def _extraer_empresa(user):
    """Obtiene el nombre de la empresa desde company si está disponible."""
    company = user.get('company')
    if isinstance(company, dict):
        return company.get('name', '')
    return ''


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id',
            'Nombre',
            'Usuario',
            'Correo',
            'Teléfono',
            'Ciudad',
            'Empresa',
        ]
        tabla.max_width = {
            'Id': 6,
            'Nombre': 22,
            'Usuario': 16,
            'Correo': 24,
            'Teléfono': 18,
            'Ciudad': 16,
            'Empresa': 20,
        }

        for user in respuesta.json():
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                user['phone'],
                _extraer_ciudad(user),
                _extraer_empresa(user),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


def post_users(name, username, email, phone, website):
    """Crea un usuario con los datos indicados."""
    user = {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website,
    }
    respuesta = requests.post(users_url, json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, phone, website):
    """Actualiza los datos de un usuario existente."""
    user = {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website,
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')