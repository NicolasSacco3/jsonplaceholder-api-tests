import pytest

@pytest.fixture
def posts_data():
    return {
       "title":"Primer posteo",
       "body":"Cuerpo del posteo",
       "userId": 1
    }

@pytest.fixture
def user_data():
    return{
        "name": "Nicolás",
        "username": "sacco.c",
        "email": "sacco@gmail.com"
    }

@pytest.fixture
def updated_user_data():
    return {
        "name": "Nicolas Sacco Updated",
        "username": "nicolassacco_v2",
        "email": "nicolas_updated@test.com"
    }

def pytest_html_report_title(report):
    report.title = "Reporte Api JsonPlaceholder - Post"