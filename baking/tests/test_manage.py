"""
baking.manage development server.
"""

# Generic
import importlib
import sys
import types


def test_development_server_is_local_only_by_default(monkeypatch):
    # The development config enables the Werkzeug debugger, so it must not listen on every interface
    import baking.main

    calls = []
    fake_app = types.SimpleNamespace(config={'DEBUG': True}, run=lambda **kwargs: calls.append(kwargs))
    monkeypatch.setattr(baking.main, 'create_app', lambda: fake_app)
    monkeypatch.delitem(sys.modules, 'baking.manage', raising=False)
    manage = importlib.import_module('baking.manage')
    monkeypatch.delitem(sys.modules, 'baking.manage')

    manage.run()

    assert calls == [{'host': '127.0.0.1', 'port': 9090, 'debug': True, 'use_reloader': False}]
