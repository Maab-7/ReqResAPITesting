# ReqRes API Testing

Proyecto de automatización de pruebas de API para [JSONPlaceholder](https://jsonplaceholder.typicode.com/) utilizando Python y Pytest.

## 🛠️ Tecnologías

- Python 3.x
- Requests
- Pytest
- Allure Reports
- Jenkins (CI/CD)

## 📁 Estructura del proyecto

```
ReqResAPITesting/
├── api/
│   └── users_api.py
├── tests/
│   └── test_users.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## ✅ Casos de prueba

| Test                      | Método | Endpoint     | Descripción                            |
| ------------------------- | ------ | ------------ | -------------------------------------- |
| `test_get_users`          | GET    | `/users`     | Obtener lista de usuarios              |
| `test_get_user_by_id`     | GET    | `/users/1`   | Obtener usuario por ID                 |
| `test_get_user_not_found` | GET    | `/users/999` | Verificar 404 para usuario inexistente |
| `test_create_post`        | POST   | `/posts`     | Crear un nuevo post                    |
| `test_update_post`        | PUT    | `/posts/1`   | Actualizar un post existente           |
| `test_delete_post`        | DELETE | `/posts/1`   | Eliminar un post                       |

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/Maab-7/ReqResAPITesting.git
cd ReqResAPITesting
```

### 2. Crear entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar tests

```bash
pytest tests/test_users.py -v
```

### 5. Ver reporte Allure

```bash
allure serve allure-results
```

## 📊 Allure Reports

El proyecto genera reportes detallados con Allure mostrando cada paso de los tests con duración y estado.

## 🔄 CI/CD

El proyecto está integrado con Jenkins para ejecución automática con generación de reportes Allure.

## 🏗️ Patrón de diseño

Implementa el patrón **API Client** separando la lógica de las llamadas HTTP de los tests.
