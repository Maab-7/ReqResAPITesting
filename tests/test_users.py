import allure
import pytest
from api.users_api import UsersAPI

@pytest.fixture
def api():
    return UsersAPI()


@allure.title("Obtener lista de usuarios")
@allure.description("Verifica que se obtiene la lista de usuarios correctamente")
def test_get_users(api):
    with allure.step("Hacer GET /users"):
        response = api.get_users()

    with allure.step("Verificar status code 200"):
        assert response.status_code == 200

    with allure.step("Verificar que la respuesta contiene usuarios"):
        data = response.json()
        assert len(data) > 0


@allure.title("Obtener usuario por ID")
@allure.description("Verifica que se obtiene un usuario específico por su ID")
def test_get_user_by_id(api):
    with allure.step("Hacer GET /users/1"):
        response = api.get_user(user_id=1)

    with allure.step("Verificar status code 200"):
        assert response.status_code == 200

    with allure.step("Verificar datos del usuario"):
        data = response.json()
        assert data["id"] == 1
        assert "email" in data
        assert "name" in data
        assert "username" in data


@allure.title("Obtener usuario inexistente")
@allure.description("Verifica que se retorna 404 para un usuario que no existe")
def test_get_user_not_found(api):
    with allure.step("Hacer GET /users/999"):
        response = api.get_user(user_id=999)

    with allure.step("Verificar status code 404"):
        assert response.status_code == 404


@allure.title("Crear post")
@allure.description("Verifica que se puede crear un nuevo post correctamente")
def test_create_post(api):
    with allure.step("Hacer POST /posts"):
        response = api.create_post(
            title="QA Engineer post",
            body="Contenido del post",
            user_id=1
        )

    with allure.step("Verificar status code 201"):
        assert response.status_code == 201

    with allure.step("Verificar datos del post creado"):
        data = response.json()
        assert data["title"] == "QA Engineer post"
        assert data["body"] == "Contenido del post"
        assert data["userId"] == 1
        assert "id" in data


@allure.title("Actualizar post")
@allure.description("Verifica que se puede actualizar un post existente")
def test_update_post(api):
    with allure.step("Hacer PUT /posts/1"):
        response = api.update_post(
            post_id=1,
            title="Post actualizado",
            body="Contenido actualizado",
            user_id=1
        )

    with allure.step("Verificar status code 200"):
        assert response.status_code == 200

    with allure.step("Verificar datos actualizados"):
        data = response.json()
        assert data["title"] == "Post actualizado"
        assert data["body"] == "Contenido actualizado"
        assert data["id"] == 1


@allure.title("Eliminar post")
@allure.description("Verifica que se puede eliminar un post correctamente")
def test_delete_post(api):
    with allure.step("Hacer DELETE /posts/1"):
        response = api.delete_post(post_id=1)

    with allure.step("Verificar status code 200"):
        assert response.status_code == 200