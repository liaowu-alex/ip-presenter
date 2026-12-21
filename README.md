# Pausewick

Let people ask questions as you present. Your avatar can pause, zoom in on a chart, and answer. You can take over at any time, then resume from the sentence where you left off.

[pausewick.com](https://pausewick.com) · [Quick start](#quick-start) · [Chinese guide](README.zh-CN.md) · [Join Discord](https://discord.gg/6TPKEReJzC) · [Report an issue](https://github.com/liaowu-alex/ip-presenter/issues)

[![The presenter pauses for a question and resumes the talk from a saved bookmark.](https://cdn.jsdelivr.net/gh/liaowu-alex/ip-presenter@fe63f45ee8e346a8703f056f95cc905227250ed3/overview.svg)](./overview.svg)

Control the script, images and answers on your computer while the audience sees a separate presentation window. The interface, demo and voice commands are in Chinese.

## Quick start

The Pausewick repository and project folder still use the name `ip-presenter`.

Use **Python 3.10+**. The built-in three-slide demo works without a model, API key or microphone.

```bash
git clone https://github.com/liaowu-alex/ip-presenter.git
cd ip-presenter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8765
```

Open <http://127.0.0.1:8765>. Keep the server on the loopback address. This research prototype has no user accounts or access controls for a shared deployment.

On macOS, you can also double-click [start.command](start.command) after cloning. The first launch downloads Python dependencies. On Windows PowerShell, use `py -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the two environment steps. Windows is untested.

### Try an interruption

The control names below are translated from Chinese.

1. In **Settings**, select **Rule-based demo** for answers and **Captions only** for playback.
2. Open the text and queue panel under **Interaction**. Select slide **02**, press **Start**, then click the first suggested question, *Why this chart?*
3. Watch the view zoom in on **B**. The presenter explains that the bars are examples with no real measurements.
4. Press **Resume**. The bookmark restores the slide and restarts the interrupted sentence.

## Prepare your own talk

- Import PNG, JPEG or WebP slides and an avatar. Write a script for each slide and mark regions to zoom into or compare side by side.
- Add knowledge cards under **Content** and mark the ones you have reviewed. The presenter uses approved text and region names for Q&A. It cannot infer facts from the slide pixels.
- Open the audience window, queue questions or take over to answer in person. The demo robot blinks and moves its mouth with the audio volume. Precise lip sync and video avatars are outside this release.
- The browser saves your work locally. To switch browsers, export and import a JSON backup. Check for private images, scripts and cards before sharing it.

[Asset guide](docs/ASSETS.md) · [Architecture](docs/ARCHITECTURE.md)

## Optional live voice

Select **Qwen Realtime** and open **Configure Qwen**. Enter your API key, workspace ID and corresponding region, then save and check the connection. Your account needs access to the [configured model](backend/qwen_realtime.py) in that region.

Under **Settings**, pick a [voice](https://help.aliyun.com/zh/model-studio/omni-voice-list) for both narration and answers. Options include Tina (default), Serena, Maia and Liora Mira. End the session before switching voices.

Start a voice session, allow microphone access and use the [Chinese commands](README.zh-CN.md) to start, pause, resume or take over. The automated tests simulate the provider. Test live audio and microphone echo on your own equipment before a talk.

Cloud voice sends audio, reviewed text and session context to the provider. The backend saves credentials in `.runtime/qwen.json` and the voice preference in `.runtime/qwen-voice.json`. Both files stay out of Git and project exports. See [security notes](SECURITY.md).

## Development

The [browser app](frontend/) uses vanilla JavaScript and the [local API](backend/) uses FastAPI. For tests and the offline build, use Node.js 20+ and the activated Python environment.

```bash
python -m pip install -r requirements-dev.txt
npm test
python -m pytest -q
python scripts/check_public_release.py
npm run build
```

The [build script](scripts/build_preview.py) generates a standalone HTML preview in the repository root. Keep it out of Git. Live voice still needs the local backend.

[Tests](tests/) · [Validation notes](docs/VALIDATION.md) · [Changelog](CHANGELOG.md) · [Publishing guide](docs/PUBLISHING.md)

## Contributing and licensing

[Contributions](CONTRIBUTING.md) are welcome. Keep credentials, recordings and private materials out of issues and pull requests.

The [MIT license](LICENSE) covers the original code and generic demo. The author's private artwork, characters, source assets, scripts, recordings and experiments are excluded. Use materials you have permission to share. See [third-party notices](THIRD_PARTY_NOTICES.md) for dependency licenses.
