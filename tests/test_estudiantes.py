import pytest


def test_crear_estudiante(client, marc):
    response = client.post("/estudiantes", json=marc)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] > 0
    assert body["nombre"] == "Marc"
    assert body["apellidos"] == "Nebot Ortega"
    assert body["titulado"] is False


def test_listar_estudiantes(client, marc, lucia):
    client.post("/estudiantes", json=marc)
    client.post("/estudiantes", json=lucia)
    response = client.get("/estudiantes")
    assert response.status_code == 200
    assert [e["nombre"] for e in response.json()] == ["Marc", "Lucía"]


def test_obtener_estudiante(client, marc):
    estudiante_id = client.post("/estudiantes", json=marc).json()["id"]
    response = client.get(f"/estudiantes/{estudiante_id}")
    assert response.status_code == 200
    assert response.json()["email"] == "marc@example.com"


def test_marcar_titulado(client, marc):
    estudiante_id = client.post("/estudiantes", json=marc).json()["id"]
    response = client.put(f"/estudiantes/{estudiante_id}", json={"titulado": True})
    assert response.status_code == 200
    assert response.json()["titulado"] is True


def test_eliminar_estudiante(client, marc):
    estudiante_id = client.post("/estudiantes", json=marc).json()["id"]
    response = client.delete(f"/estudiantes/{estudiante_id}")
    assert response.status_code == 204
    assert client.get(f"/estudiantes/{estudiante_id}").status_code == 404


def test_email_repetido(client, marc, lucia):
    client.post("/estudiantes", json=marc)
    duplicado = {**lucia, "email": marc["email"]}
    response = client.post("/estudiantes", json=duplicado)
    assert response.status_code == 409
    assert response.json() == {"detail": "Email ya utilizado"}
    assert len(client.get("/estudiantes").json()) == 1


@pytest.mark.parametrize(
    "cambios",
    [
        {"email": "no-es-un-email"},
        {"edad": 17},
        {"nombre": "X"},
        {"master": ""},
    ],
)
def test_datos_invalidos(client, marc, cambios):
    response = client.post("/estudiantes", json={**marc, **cambios})
    assert response.status_code == 422
    assert client.get("/estudiantes").json() == []
