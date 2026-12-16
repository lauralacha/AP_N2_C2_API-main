"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment,
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_comment():
    """Solicita un ID de comentario dentro del rango disponible."""
    while True:
        id_comment = _solicitar_entero('Ingrese ID del comentario [1-500]: ')
        if 1 <= id_comment <= 500:
            return id_comment
        print('El ID del comentario debe estar entre 1 y 500.')


def _solicitar_id_post_asociado():
    """Solicita el ID de publicación asociada dentro del rango disponible."""
    while True:
        post_id = _solicitar_entero('Ingrese ID de publicación [1-100]: ')
        if 1 <= post_id <= 100:
            return post_id
        print('El ID de publicación debe estar entre 1 y 100.')


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ['Id', 'Id Post', 'Nombre', 'Correo', 'Contenido']
    tabla_comment.add_row([
        comment['id'],
        comment['postId'],
        comment['name'],
        comment['email'],
        comment['body'],
    ])
    print(tabla_comment)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    post_id = _solicitar_id_post_asociado()
    name = input('Nombre del comentario: ')
    email = input('Correo electrónico: ')
    body = input('Contenido del comentario: ')

    post_comments(post_id, name, email, body)


def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comment = _solicitar_id_comment()
    post_id = _solicitar_id_post_asociado()
    name = input('Nuevo nombre del comentario: ')
    email = input('Nuevo correo electrónico: ')
    body = input('Nuevo contenido del comentario: ')

    update_comment(id_comment, post_id, name, email, body)


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)
    