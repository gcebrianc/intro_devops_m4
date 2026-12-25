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
    assert response.json()["email"] == "marcneor@gmail.com"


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
