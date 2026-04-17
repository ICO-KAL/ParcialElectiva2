from app import create_app



def test_home_returns_hello_world():
    client = create_app().test_client()
    response = client.get('/')

    assert response.status_code == 200
    assert 'Hola Mundo CI/CD' in response.get_data(as_text=True)



def test_health_endpoint_returns_ok():
    client = create_app().test_client()
    response = client.get('/health')

    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}
