from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_css_esta_disponivel_sem_autenticacao():
    response = client.get("/static/css/style.css")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/css")


def test_registro_exibe_mensagem_de_senhas_diferentes():
    response = client.post(
        "/registro/",
        data={
            "nome": "João da Silva",
            "email": "joao@example.com",
            "senha": "senha-segura",
            "confirma_senha": "outra-senha",
        },
    )

    assert response.status_code == 200
    assert "As senhas não coincidem" in response.text
    assert 'class="form-alert" role="alert"' in response.text
