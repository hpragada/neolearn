
from fastapi.testclient import TestClient
from backend import main

client = TestClient(main.app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "NeoLearn AI running" in response.json()["message"]


def test_ask_endpoint(monkeypatch):
    def mock_ask_groq(prompt):
        return {
            "choices": [
                {
                    "message": {
                        "content": "Python is a programming language."
                    }
                }
            ]
        }

    monkeypatch.setattr(main, "ask_groq", mock_ask_groq)

    response = client.post(
        "/ask",
        json={
            "subject": "Python",
            "question": "What is Python?"
        }
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Python is a programming language."


def test_quiz_endpoint(monkeypatch):
    def mock_ask_groq(prompt):
        return {
            "choices": [
                {
                    "message": {
                        "content": "Question 1: What is Python?"
                    }
                }
            ]
        }

    monkeypatch.setattr(main, "ask_groq", mock_ask_groq)

    response = client.post(
        "/quiz",
        json={"notes": "Python is a programming language."}
    )

    assert response.status_code == 200
    assert "Question 1" in response.json()["quiz"]
