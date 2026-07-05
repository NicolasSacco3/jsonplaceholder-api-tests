# 🧪 JSONPlaceholder API Tests

Proyecto de automatización de pruebas de API REST utilizando **Python**, **Pytest** y **Requests**, aplicando el patrón **Page Object Model (POM)** adaptado a testing de APIs.

## 🛠️ Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.x | Lenguaje principal |
| Pytest | Framework de testing |
| Requests | Llamadas HTTP |
| pytest-check | Soft assertions |
| pytest-html | Reporte HTML |

## 📁 Estructura del proyecto

```
jsonplaceholder-api-tests/
├── pages/
│   ├── posts_api_page.py     # Métodos HTTP para /posts
│   └── users_api_page.py     # Métodos HTTP para /users (CRUD completo)
├── tests/
│   ├── test_posts.py         # Tests de posts
│   └── test_users.py         # Tests de usuarios
├── utils/
│   └── logger.py             # Configuración de logs
├── reports/                  # Reportes HTML generados
├── conftest.py               # Fixtures globales
├── pytest.ini                # Configuración de Pytest
└── requirements.txt          # Dependencias
```

## 📋 Casos de prueba

### Posts (`/posts`)

| ID | Test | Método | Descripción |
|----|------|--------|-------------|
| TC01 | test_get_one_posts | GET | Obtiene un post por ID y valida body |
| TC02 | test_all_post | GET | Obtiene todos los posts y valida lista |
| TC03 | test_create_post | POST | Crea un post y valida el response |

### Users (`/users`)

| ID | Test | Método | Descripción |
|----|------|--------|-------------|
| TC04 | test_get_one_user | GET | Obtiene usuario por ID |
| TC05 | test_get_all_users | GET | Obtiene todos los usuarios |
| TC06 | test_get_posts_by_user | GET | Obtiene posts de un usuario |
| TC07 | test_user_not_found | GET | Valida 404 para usuario inexistente |
| TC08 | test_create_user | POST | Crea usuario y valida response |
| TC09 | test_create_user_missing_fields | POST | Crea usuario con campos vacíos |
| TC10 | test_update_user | PUT | Actualiza usuario completo |
| TC11 | test_update_nonexistent_user | PUT | Valida error en usuario inexistente |
| TC12 | test_patch_user_email | PATCH | Actualiza solo el email |
| TC13 | test_patch_user_name | PATCH | Actualiza solo el name |
| TC14 | test_delete_user | DELETE | Elimina un usuario |
| TC15 | test_delete_nonexistent_user | DELETE | Elimina usuario inexistente |

## ▶️ Cómo ejecutar

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar todos los tests
pytest

# Ejecutar solo los tests de usuarios
pytest tests/test_users.py

# Ejecutar solo los tests de posts
pytest tests/test_posts.py
```

El reporte HTML se genera automáticamente en `reports/report.html`.

## 👤 Autor

**Nicolás Sacco**  
[GitHub](https://github.com/NicolasSacco3) · [LinkedIn](https://linkedin.com/in/nicolas-sacco-35a0452a8)