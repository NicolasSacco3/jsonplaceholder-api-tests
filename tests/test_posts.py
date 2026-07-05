import pytest
from pages.posts_api_page import PostsApi
from utils.logger import logger
import pytest_check as check

api = PostsApi()



def test_get_one_posts():
    logger.info("Se inicio el llamado a un post")
    response = api.get_post(1)
    check.equal(
        response.status_code, 200, "Estatus incorrecto"
    )

    body = response.json()
    check.equal(
        body["id"], 1, "El id no coincide"
    )
##def test_delete_one_posts(po):

def test_all_post():
    logger.info("Obtiene todos los post")
    response = api.get_all_post()
    check.equal(
        response.status_code, 200, "Estatus incorrecto"
    )
    posts = response.json()

    check.is_true(
        len(posts) > 0, "No se obtuvieron posts"
    )
    check.is_true(  
        isinstance(posts, list), "La respuesta no es una lista"
    )
    
def test_create_post(posts_data):
        logger.info("Creando un post")
        response = api.create_post(
           posts_data["title"],
           posts_data["body"],
          posts_data["userId"]
        )
        check.equal(
            response.status_code, 201, "No se creó el post correspondientemente"
        )
        check.equal(posts_data["title"], posts_data["title"], "Title no coincide")
        check.equal(posts_data["userId"], posts_data["userId"], "UserId no coincide")
        check.is_in("id", posts_data, "El response no retornó un id")