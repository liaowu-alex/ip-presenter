# Pausewick 交互式数字人演讲

[![English](https://cdn.jsdelivr.net/gh/liaowu-alex/ip-presenter@d6117995dfa10aab8b17aca0548f9e6d8f0292cd/lang-en.svg)](README.md#pausewick "Switch to English") [![简体中文](https://cdn.jsdelivr.net/gh/liaowu-alex/ip-presenter@d6117995dfa10aab8b17aca0548f9e6d8f0292cd/lang-zh-active.svg)](#pausewick-交互式数字人演讲 "简体中文") &nbsp; ![Python 3.10+ · 后端 FastAPI · 许可 MIT](https://cdn.jsdelivr.net/gh/liaowu-alex/ip-presenter@d6117995dfa10aab8b17aca0548f9e6d8f0292cd/badges.zh-CN.svg)

讲到一半，有人问起图表里的某根柱子。Pausewick 会记住讲到哪一句，放大相关区域，等你答完再从那一句继续。

**产品官网** · [pausewick.com](https://pausewick.com)<br>
**[加入 Discord 交流群](https://discord.gg/6TPKEReJzC)** · 在 `#ip-presenter` 频道交流演讲技巧和现场问答经验。

[快速开始](#快速开始) · [反馈问题](https://github.com/liaowu-alex/ip-presenter/issues)

![讲解第 2 页时，Pausewick 放大 B 区域回答提问，随后从书签处继续讲解。](https://cdn.jsdelivr.net/gh/liaowu-alex/ip-presenter@d6117995dfa10aab8b17aca0548f9e6d8f0292cd/demo.zh-CN.gif)

[演示视频 · 7.3 秒 MP4](https://github.com/liaowu-alex/ip-presenter/blob/d6117995dfa10aab8b17aca0548f9e6d8f0292cd/demo.zh-CN.mp4) · [视频和截图 ZIP](https://github.com/liaowu-alex/ip-presenter/archive/d6117995dfa10aab8b17aca0548f9e6d8f0292cd.zip)

这段无声录屏使用内置示例、规则回答和字幕预览。图表只演示交互，没有真实测量值。

## 演讲工作台

![左侧选择第 2 页，中间预览画面并编辑讲稿，右侧显示已审核的知识卡。](https://cdn.jsdelivr.net/gh/liaowu-alex/ip-presenter@d6117995dfa10aab8b17aca0548f9e6d8f0292cd/workspace.zh-CN.jpg)

左边选页，中间写讲稿、标记重点区域，右边管理可用于回答的知识卡。截图里的 **IP Presenter** 是界面沿用的旧名称。

前端使用原生 JavaScript，后端使用 FastAPI。公开示例包含几何机器人和通用图表。

## 功能

- 按句播放讲稿，暂停与打断后保留主讲书签。
- 图片缩放、区域聚焦、并排对比、独立观众窗口。
- 问题队列、作者接管、依据审核知识卡回答。
- 千问实时语音、可保存的音色选择、工具调用、输出音量驱动简单嘴部开合。
- 项目编辑、浏览器保存、JSON 导入与导出。

这是研究原型，精确唇形同步、视频人物和模型实验不在本次公开范围。

## 快速开始

启动工作台需要 Python 3.10 或更高版本。内置演示无需 API Key、麦克风或 Node.js。

先下载源码并进入项目目录。Pausewick 的仓库名仍是 `ip-presenter`。如果已下载源码，直接在含有 `requirements.txt` 的目录打开终端，跳过下面两行。

```bash
git clone https://github.com/liaowu-alex/ip-presenter.git
cd ip-presenter
```

在 macOS 或 Linux 上，运行以下命令创建虚拟环境、安装依赖并启动服务。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8765
```

在 Windows PowerShell 中，将上面创建和激活虚拟环境的两行换成以下命令，再执行安装依赖和启动服务的两行。Windows 尚未实际验证。

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

打开 <http://127.0.0.1:8765>。在设置中选择规则演示和字幕模式，即可体验演讲与提问。

macOS 也可以在下载源码后直接双击 [start.command](start.command)。脚本会在首次启动时联网安装 Python 依赖。

### 配置实时语音

1. 选择“千问 · 实时语音”，点击“配置千问”。
2. 填写自己的 API Key、Workspace ID 和对应地域，保存并检查连接。
3. 验证通过后开启语音会话，允许浏览器使用麦克风。
4. 可以说“开始汇报”“停一下”“继续汇报”或“我来回答”。

在“设置 → 千问音色”中选择声音，选择后自动保存在本机。默认 Tina，也可选择 Serena、Maia 或 Liora Mira；候选名称参照[官方音色列表](https://help.aliyun.com/zh/model-studio/omni-voice-list)。会话进行时暂不能更换音色，结束后选择新音色并重新开启即可。每次会话的汇报朗读与回答共用同一音色。

默认模型见 `backend/qwen_realtime.py`，使用者需自行取得对应地域与模型权限。测试使用模拟接口，不表示云端账户或真人语音验收通过。

密钥保存在本机 `.runtime/qwen.json`，音色偏好单独保存在 `.runtime/qwen-voice.json`；两者都不进入 Git 或导出的项目文件。使用云端语音时，音频、审核后的文本资料与必要会话状态会发往提供方。详见 [安全说明](SECURITY.md)。

## 目录与开发

| 路径 | 用途 |
| --- | --- |
| `frontend/` | 工作台、演讲状态、音频播放与通用演示 |
| `backend/` | 本地 API、实时语音会话、录制接口 |
| `scripts/` | 启动、离线构建、发布内容检查 |
| `tests/` | 不依赖原始素材的核心测试 |
| `docs/` | 架构、素材导入、验证与发布说明 |

运行以下命令前，请先激活虚拟环境，并安装 Node.js 20 或更高版本。

```bash
python -m pip install -r requirements-dev.txt
npm test
python -m pytest -q
python scripts/check_public_release.py
npm run build
```

构建生成 `直接预览.html`，可离线查看工作台；实时语音仍需本地后端。构建产物不提交到 Git。

## 素材与公开范围

通过界面上传自己的 PNG、JPEG、WebP，编辑讲稿和知识卡，再导出项目备份。见 [素材说明](docs/ASSETS.md) 和 [架构](docs/ARCHITECTURE.md)。

公开范围限于通用工作台代码和独立生成的示例。原作者的设计内容、IP 形象、图片、源文件、私人讲稿、历史实验页面与数据均不提供，也不属于本仓库的许可范围。

## 更新与维护

近期变更见 [更新记录](CHANGELOG.md)，验证范围见 [验证记录](docs/VALIDATION.md)。维护现有仓库请参考 [同步与发布指南](docs/PUBLISHING.md)。

## 贡献与许可

欢迎提交修复和文档改进，参见 [贡献指南](CONTRIBUTING.md)。不要在 Issue 或 PR 中提交凭证、录音或私人素材。

自有代码与通用演示采用 [MIT License](LICENSE)。第三方依赖保留其原有许可，参见 [第三方说明](THIRD_PARTY_NOTICES.md)。
