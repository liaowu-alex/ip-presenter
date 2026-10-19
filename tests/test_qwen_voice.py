import asyncio
import json

import pytest
from fastapi.testclient import TestClient
from backend import app, qwen_voice as voice, qwen_realtime as qwen

HEADERS = {'X-IP-Presenter': '1'}


def test_catalog_and_persistence_are_separate_from_credentials():
    with TestClient(app.app) as client:
        catalog = client.get('/api/qwen/voices').json()
        assert catalog['selected'] == 'Tina'
        assert [v['id'] for v in catalog['voices']] == ['Tina', 'Serena', 'Maia', 'Liora Mira']
        saved = client.post('/api/qwen/voice', json={'voice': 'Liora Mira'}, headers=HEADERS)
        assert saved.status_code == 200
        assert saved.json() == {'selected': 'Liora Mira', 'reconnectRequired': True}
        assert client.get('/api/qwen/voices').json()['selected'] == 'Liora Mira'
        assert client.get('/api/qwen/config').json()['voice'] == 'Liora Mira'
    assert json.loads(voice.PATH.read_text()) == {'voice': 'Liora Mira'}
    assert list(voice.PATH.parent.iterdir()) == [voice.PATH]


@pytest.mark.parametrize('content', ['{', 'null', '[]', '42', '{}', '{"voice": []}', '{"voice": "unknown"}'])
def test_invalid_local_preference_falls_back_without_breaking_startup(content):
    voice.PATH.parent.mkdir(parents=True)
    voice.PATH.write_text(content)
    assert voice.selected_voice() == 'Tina'


def test_rejected_requests_do_not_replace_saved_preference():
    voice.save_voice('Serena')
    with TestClient(app.app) as client:
        assert client.post('/api/qwen/voice', json={'voice': 'Maia'}).status_code == 403
        for bad in ['', 'unknown']:
            assert client.post('/api/qwen/voice', json={'voice': bad}, headers=HEADERS).status_code == 400
        assert client.post('/api/qwen/voice', json={'voice': 'Maia', 'extra': 1}, headers=HEADERS).status_code == 422
    assert voice.selected_voice() == 'Serena'


def test_failed_atomic_save_preserves_previous_choice(monkeypatch):
    voice.save_voice('Serena')
    def fail(*args):
        raise OSError('write failed')
    monkeypatch.setattr(voice.os, 'replace', fail)
    with TestClient(app.app) as client:
        response = client.post('/api/qwen/voice', json={'voice': 'Maia'}, headers=HEADERS)
    assert response.status_code == 503
    assert voice.selected_voice() == 'Serena'
    assert list(voice.PATH.parent.iterdir()) == [voice.PATH]


def test_isolated_narration_keeps_session_voice_after_preference_changes():
    class Socket:
        def __init__(self):
            self.packets = iter([
                {'type': 'session.created'}, {'type': 'session.updated'},
                {'type': 'response.created', 'response': {'id': 'r1'}},
                {'type': 'response.done', 'response': {'id': 'r1', 'status': 'completed'}},
            ])
            self.sent = []
        async def __aenter__(self): return self
        async def __aexit__(self, *args): pass
        async def recv(self): return json.dumps(next(self.packets))
        def __aiter__(self): return self
        async def __anext__(self): return await self.recv()
        async def send(self, data): self.sent.append(json.loads(data))

    class Client:
        def __init__(self): self.sent = []
        async def send_json(self, packet): self.sent.append(packet)

    async def run():
        socket, client = Socket(), Client()
        voice.save_voice('Serena')
        bridge = qwen.Bridge(None, client, 'prompt', narration_factory=lambda: socket, voice=voice.selected_voice())
        voice.save_voice('Maia')
        await bridge.narrate_isolated('这是一段示例讲稿。', 'n1')
        assert socket.sent[0]['session']['voice'] == 'Serena'
        assert client.sent[0]['event']['voice'] == 'Serena'
        assert all(packet['type'] != 'error' for packet in client.sent)
    asyncio.run(run())
