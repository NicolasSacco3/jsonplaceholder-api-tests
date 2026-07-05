import pytest
import pytest_check as check
from pages.users_api_page import UsersApi
from utils.logger import logger


api = UsersApi()

# ─── READ ────────────────────────────────────────────────────

def test_get_one_user():
    logger.info("Obteniendo un usuario por ID")
    response = api.get_user(1)
    check.equal(response.status_code, 200, "Status incorrecto")

    body = response.json()
    check.equal(body["id"], 1, "ID no coincide")
    check.is_in("email", body, "Falta el campo email")
    check.is_in("username", body, "Falta el campo username")
    check.is_in("name", body, "Falta el campo name")

def test_get_all_users():
    logger.info("Obteniendo todos los usuarios")
    response = api.get_all_users()
    check.equal(response.status_code, 200, "Status incorrecto")

    users = response.json()
    check.is_true(isinstance(users, list), "La respuesta no es lista")
    check.equal(len(users), 10, "JSONPlaceholder siempre retorna 10 usuarios")

def test_get_posts_by_user():
    logger.info("Obteniendo posts del usuario 1")
    response = api.get_posts_by_user(1)
    check.equal(response.status_code, 200, "Status incorrecto")

    posts = response.json()
    check.is_true(len(posts) > 0, "El usuario no tiene posts")
    check.is_true(
        all(p["userId"] == 1 for p in posts),
        "Hay posts que no pertenecen al usuario"
    )

def test_user_not_found():
    logger.info("Probando usuario inexistente")
    response = api.get_user(9999)
    check.equal(response.status_code, 404, "Debería retornar 404")


# ─── CREATE ──────────────────────────────────────────────────

def test_create_user(user_data):
    logger.info("Creando un usuario nuevo")
    response = api.create_user(
        user_data["name"],
        user_data["username"],
        user_data["email"]
    )
    check.equal(response.status_code, 201, "No se creó el usuario")

    body = response.json()
    check.equal(body["name"], user_data["name"], "Name no coincide")
    check.equal(body["username"], user_data["username"], "Username no coincide")
    check.equal(body["email"], user_data["email"], "Email no coincide")
    check.is_in("id", body, "El response no retornó un id")

def test_create_user_missing_fields():
    logger.info("Creando usuario sin campos requeridos")
    # JSONPlaceholder acepta igual, pero validamos que al menos responda
    response = api.create_user("", "", "")
    check.equal(response.status_code, 201, "Se esperaba respuesta del servidor")


# ─── UPDATE (PUT) ─────────────────────────────────────────────

def test_update_user(updated_user_data):
    logger.info("Actualizando usuario completo con PUT")
    response = api.update_user(
        1,
        updated_user_data["name"],
        updated_user_data["username"],
        updated_user_data["email"]
    )
    check.equal(response.status_code, 200, "No se actualizó el usuario")

    body = response.json()
    check.equal(body["id"], 1, "El ID no corresponde")
    check.equal(body["name"], updated_user_data["name"], "Name no se actualizó")
    check.equal(body["email"], updated_user_data["email"], "Email no se actualizó")

def test_update_nonexistent_user(api, updated_user_data):
    logger.info("Intentando actualizar usuario inexistente")
    response = api.update_user(
        9999,
        updated_user_data["name"],
        updated_user_data["username"],
        updated_user_data["email"]
    )
    # JSONPlaceholder retorna 500 para IDs que no existen en PUT
    check.is_true(
        response.status_code in [404, 500],
        "Se esperaba error al actualizar usuario inexistente"
    )


# ─── PATCH ───────────────────────────────────────────────────

def test_patch_user_email():
    logger.info("Actualizando solo el email con PATCH")
    response = api.patch_user(1, {"email": "nuevo@email.com"})
    check.equal(response.status_code, 200, "PATCH falló")

    body = response.json()
    check.equal(body["email"], "nuevo@email.com", "El email no se actualizó")
    check.is_in("name", body, "PATCH no debería eliminar otros campos")

def test_patch_user_name():
    logger.info("Actualizando solo el name con PATCH")
    response = api.patch_user(1, {"name": "Nombre Parcheado"})
    check.equal(response.status_code, 200, "PATCH falló")

    body = response.json()
    check.equal(body["name"], "Nombre Parcheado", "El name no se actualizó")


# ─── DELETE ──────────────────────────────────────────────────

def test_delete_user():
    logger.info("Eliminando usuario")
    response = api.delete_user(1)
    check.equal(response.status_code, 200, "No se eliminó el usuario")

def test_delete_nonexistent_user():
    logger.info("Intentando eliminar usuario inexistente")
    response = api.delete_user(9999)
    # JSONPlaceholder retorna 200 incluso para IDs inexistentes en DELETE
    check.is_true(
        response.status_code in [200, 404],
        "Se esperaba 200 o 404 al eliminar usuario inexistente"
    )