def get_auth_headers(client, name, email):
    # Create user
    user_response = client.post(
        "/users",
        json={
            "name": name,
            "email": email,
            "password": "Password123"
        }
    )

    assert user_response.status_code == 200

    # Login
    login_response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "Password123"
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    return headers, user_response.json()["id"]


def test_create_user(client):
    response = client.post(
        "/users",
        json={
            "name": "Test User",
            "email": "unique-test-user@example.com",
            "password": "Password123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Test User"
    assert data["email"] == "unique-test-user@example.com"


def test_duplicate_user(client):
    user = {
        "name": "Duplicate User",
        "email": "duplicate@example.com",
        "password": "Password123"
    }

    first_response = client.post(
        "/users",
        json=user
    )

    assert first_response.status_code == 200

    second_response = client.post(
        "/users",
        json=user
    )

    assert second_response.status_code == 409


def test_earn_reward(client):
    headers, user_id = get_auth_headers(
        client,
        "Reward User",
        "reward-user@example.com"
    )

    response = client.post(
        "/rewards/earn",
        json={
            "user_id": user_id,
            "amount": 100
        },
        headers=headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["user_id"] == user_id
    assert data["amount"] == 100
    assert data["points_earned"] == 1000


def test_earn_reward_for_unknown_user(client):
    headers, _ = get_auth_headers(
        client,
        "Reward Auth User",
        "reward-auth@example.com"
    )

    response = client.post(
        "/rewards/earn",
        json={
            "user_id": 999999,
            "amount": 100
        },
        headers=headers
    )

    assert response.status_code == 404


def test_earn_reward_with_zero_amount(client):
    headers, user_id = get_auth_headers(
        client,
        "Zero Reward User",
        "zero-reward@example.com"
    )

    response = client.post(
        "/rewards/earn",
        json={
            "user_id": user_id,
            "amount": 0
        },
        headers=headers
    )

    assert response.status_code == 422


def test_earn_reward_with_negative_amount(client):
    headers, user_id = get_auth_headers(
        client,
        "Negative Reward User",
        "negative-reward@example.com"
    )

    response = client.post(
        "/rewards/earn",
        json={
            "user_id": user_id,
            "amount": -50
        },
        headers=headers
    )

    assert response.status_code == 422


def test_get_user_points(client):
    headers, user_id = get_auth_headers(
        client,
        "Points User",
        "points-user@example.com"
    )

    # Give the user three rewards
    rewards = [50, 20, 30]

    for amount in rewards:
        response = client.post(
            "/rewards/earn",
            json={
                "user_id": user_id,
                "amount": amount
            },
            headers=headers
        )

        assert response.status_code == 200

    # Get total points
    points_response = client.get(
        f"/users/{user_id}/points",
        headers=headers
    )

    assert points_response.status_code == 200

    data = points_response.json()

    assert data["user_id"] == user_id
    assert data["total_points"] == 1000


def test_get_points_for_unknown_user(client):
    headers, _ = get_auth_headers(
        client,
        "Auth User",
        "auth-user@example.com"
    )

    response = client.get(
        "/users/999999/points",
        headers=headers
    )

    assert response.status_code == 404