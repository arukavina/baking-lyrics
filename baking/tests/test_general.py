"""
/api/v1/general endpoints.
"""

# Libs
import pytest


def test_random(client):
    response = client.get('/api/v1/general/random')

    assert response.status_code == 200
    assert 1 <= response.json['id'] <= 6
    assert response.json['title']
    assert response.json['lyrics']


def test_ping_get(client):
    response = client.get('/api/v1/general/ping')

    assert response.status_code == 200
    assert response.json == 'pong!'


def test_ping_post(client):
    response = client.post('/api/v1/general/ping')

    assert response.status_code == 200
    assert response.json == 'pong!'


def test_unknown_route_is_404(client):
    assert client.get('/api/v1/does-not-exist').status_code == 404


def test_swagger_spec_is_served(client):
    response = client.get('/api/v1/swagger.json')

    assert response.status_code == 200
    assert '/artists/' in response.json['paths']


def test_index_is_gone(client):
    assert client.get('/api/v1/general/').status_code == 404


@pytest.mark.parametrize('url', ['/api/v1/general/ping', '/api/v1/', '/api/v1/songs/999'])
def test_responses_forbid_content_type_sniffing(client, url):
    assert client.get(url).headers['X-Content-Type-Options'] == 'nosniff'


@pytest.mark.parametrize('asset, content_type', [('swagger-ui.css', 'text/css'),
                                                 ('swagger-ui-bundle.js', 'text/javascript')])
def test_swagger_ui_assets_have_the_type_nosniff_needs(client, asset, content_type):
    response = client.get(f'/swaggerui/{asset}')

    assert response.status_code == 200
    assert response.mimetype == content_type


@pytest.mark.parametrize('method, url', [
    ('post', '/api/v1/artists/'),
    ('put', '/api/v1/artists/1'),
    ('delete', '/api/v1/artists/1'),
    ('post', '/api/v1/genres/'),
    ('put', '/api/v1/genres/1'),
    ('delete', '/api/v1/genres/1'),
    ('post', '/api/v1/songs/'),
    ('put', '/api/v1/songs/1'),
    ('delete', '/api/v1/songs/1'),
])
def test_catalog_is_read_only(client, method, url):
    assert getattr(client, method)(url, json={'name': 'x'}).status_code == 405


def test_random_on_empty_catalog_is_404(aws, make_app):
    response = make_app().test_client().get('/api/v1/general/random')

    assert response.status_code == 404
    assert response.json == {'message': 'A database result was required but none was found.'}
