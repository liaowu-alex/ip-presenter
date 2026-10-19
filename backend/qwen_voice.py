"""Local voice preference, stored separately from credentials and project data."""
import json
import os
from pathlib import Path
import tempfile

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict

PATH = Path(__file__).resolve().parents[1] / '.runtime/qwen-voice.json'
DEFAULT_VOICE = 'Tina'
VOICES = [
    {'id': 'Tina', 'label': '甜甜 · Tina'},
    {'id': 'Serena', 'label': '苏瑶 · Serena'},
    {'id': 'Maia', 'label': '四月 · Maia'},
    {'id': 'Liora Mira', 'label': '清欢 · Liora Mira'},
]
router = APIRouter(prefix='/api/qwen')


def check_voice(voice):
    if not isinstance(voice, str) or voice not in {v['id'] for v in VOICES}:
        raise HTTPException(400, '请选择候选列表中的千问音色')
    return voice


def selected_voice():
    try:
        return check_voice(json.loads(PATH.read_text(encoding='utf-8'))['voice'])
    except (OSError, ValueError, KeyError, TypeError, HTTPException):
        return DEFAULT_VOICE


def save_voice(voice):
    voice = check_voice(voice)
    PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=PATH.parent,
                                         prefix='qwen-voice-', suffix='.tmp', delete=False) as stream:
            temporary = Path(stream.name)
            json.dump({'voice': voice}, stream, ensure_ascii=False)
        os.replace(temporary, PATH)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


class VoiceChoice(BaseModel):
    model_config = ConfigDict(extra='forbid')
    voice: str


@router.get('/voices')
async def voices():
    from backend.qwen_realtime import MODEL
    return {'selected': selected_voice(), 'model': MODEL, 'voices': VOICES,
            'source': 'https://help.aliyun.com/zh/model-studio/omni-voice-list'}


@router.post('/voice')
async def choose(body: VoiceChoice):
    try:
        save_voice(body.voice)
    except OSError:
        raise HTTPException(503, '音色未保存，请检查本机运行目录是否可写。') from None
    return {'selected': body.voice, 'reconnectRequired': True}
