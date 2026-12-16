"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo,
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_todo():
    """Solicita un ID de tarea dentro del rango disponible."""
    while True:
        id_todo = _solicitar_entero('Ingrese ID de la tarea [1-200]: ')
        if 1 <= id_todo <= 200:
            return id_todo
        print('El ID de la tarea debe estar entre 1 y 200.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_completada():
    """Solicita si la tarea está completada y devuelve un booleano."""
    while True:
        respuesta = input('¿Está completada? [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí', 'true', '1'):
            return True
        if respuesta in ('n', 'no', 'false', '0'):
            return False
        print('Ingrese "s" para sí o "n" para no.')


def obtener_todos():
    """Consulta las tareas en negocio y las muestra en una tabla."""
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    estado = 'Sí' if todo['completed'] else 'No'
    tabla_todo.add_row([todo['id'], todo['userId'], todo['title'], estado])
    print(tabla_todo)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    id_usuario = _solicitar_id_usuario()
    titulo = input('Título de la tarea: ')
    completada = _solicitar_completada()

    post_todos(id_usuario, titulo, completada)


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    id_todo = _solicitar_id_todo()
    id_usuario = _solicitar_id_usuario()
    titulo = input('Nuevo título de la tarea: ')
    completada = _solicitar_completada()

    update_todo(id_todo, id_usuario, titulo, completada)


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    id_todo = _solicitar_entero('Ingrese ID de la tarea: ')
    delete_todo(id_todo)