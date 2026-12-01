from fastapi.testclient import TestClient

from task_5_advanced import app


client = TestClient(app)


def create_task(title):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 201
    return response.json()["id"]


def test_create_task():
    response = client.post("/tasks", json={"title": "Изучить TDD"})

    assert response.status_code == 201
    assert response.json()["title"] == "Изучить TDD"
    assert response.json()["completed"] is False
    assert response.json()["id"] > 0


def test_get_task():
    task_id = create_task("Прочитать документацию")

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Прочитать документацию"


def test_update_task():
    task_id = create_task("Завершить лабораторную")

    response = client.put(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_delete_task():
    task_id = create_task("Удалить задачу")

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204
    assert client.get(f"/tasks/{task_id}").status_code == 404


def test_unknown_task():
    response = client.get("/tasks/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Задача не найдена"


def test_empty_title():
    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 422