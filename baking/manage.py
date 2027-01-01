"""
WSGI entry point and Flask CLI target.

The app is built from the config file named by the APP_CONFIG_FILE environment variable
(or a `.env` file at the repository root), e.g. APP_CONFIG_FILE=config/development.py.

Usage:
    gunicorn baking.manage:app
    flask --app baking.manage run --port 9090      # development server (the historical port is 9090)
    python -m baking.manage                        # same as `flask run` on 127.0.0.1:9090

Tests are run with pytest (`uv run pytest`).
"""

# Own
from baking.main import create_app

app = create_app()


def run(host='127.0.0.1', port=9090):
    """
    Runs the development server (replacement for the old Flask-Script `run` command). Local only by default: the
    development config enables the Werkzeug debugger, which can run code and must not be reachable from the network.
    """
    app.run(host=host,
            port=port,
            debug=app.config['DEBUG'],
            use_reloader=False)


if __name__ == '__main__':
    run()
