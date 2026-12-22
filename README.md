<div align="center">

# ELECTRON-TREE

### A modular intelligent assistant inspired by the Proton-One concept.

**Intelligence in operation.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Architecture](https://img.shields.io/badge/Architecture-Modular-orange)](#architecture)
[![Status](https://img.shields.io/badge/Status-Active%20Development-yellow)](#project-status)
[![Language](https://img.shields.io/badge/Language-PT--BR-green)](#language)

</div>

---

## Overview

**Electron-tree** is a modular artificial intelligence assistant designed to connect natural-language interaction with local computer operations.

Inspired by the operational philosophy of **Proton-One** and advanced fictional AI systems, the project aims to provide a structured foundation for intelligent assistants: a central reasoning interface, a set of independent capabilities, a memory layer, and a user interface.

Electron-tree is not intended to be a collection of unrelated commands. Its architecture is organized around a central runtime that interprets requests, selects available tools, executes operations, and returns results to the operator.

The project is also designed to serve as a reusable foundation for future systems in the same family. New assistants can inherit its core architecture while receiving their own identity, configuration, tools, and interface.

> **Design principle:** the intelligence belongs in the core; capabilities belong in independent modules.

## Project goals

- Provide a persistent, voice-enabled assistant experience.
- Connect natural-language requests to real computer operations.
- Keep system capabilities separated into reusable modules.
- Maintain contextual information through a memory layer.
- Support visual analysis through a dedicated vision module.
- Make it possible to expand the system without rewriting its central runtime.

## Core concepts

| Component | Responsibility |
|---|---|
| Core | Identity, instructions, configuration, and central behavior |
| Runtime | Session management, audio flow, and tool orchestration |
| Actions | Independent capabilities that interact with the operating system |
| Memory | Context extraction, persistence, and retrieval |
| Vision | Screen or camera input analysis |
| GUI | Operator interface and system status |

---

## Architecture

Electron-tree follows a modular architecture. The main runtime coordinates the components but does not need to contain the implementation of every capability.

[![Architecture diagram of cybiskauan/electron-tree](https://gitdiagram.com/cybiskauan/electron-tree/diagram.png)](https://gitdiagram.com/cybiskauan/electron-tree?utm_source=readme&utm_medium=picture)

*The tree above represents the intended organization. Some directories may still be under construction or may differ between development branches.*

### 1. Core

The `core/` directory contains the assistant's identity and behavioral instructions.

- `prompt.txt` defines the assistant's role, communication style, operating principles, and limitations.
- Runtime configuration determines which model and capabilities are available.
- The core should remain independent from the implementation details of individual actions.

The system prompt is not a substitute for application security. Actual permissions and safeguards must be enforced by the Python modules that execute operations.

### 2. Runtime and orchestration

`main.py` currently acts as the application entry point and runtime coordinator.

Its responsibilities include:

- Loading the API configuration and system prompt.
- Creating the model client and live session.
- Managing microphone input and audio output.
- Maintaining asynchronous communication queues.
- Receiving model responses and tool calls.
- Dispatching calls to the corresponding action modules.
- Returning execution results to the model.
- Handling connection failures and reconnection attempts.
- Updating the graphical interface with the current state.

The runtime is intended to coordinate components, not absorb their internal logic. As the project evolves, responsibilities can be extracted into dedicated runtime modules.

### 3. Actions

The `actions/` directory contains the assistant's operational capabilities.

Each action should have a narrow responsibility, a predictable interface, and its own error handling.

| Module | Purpose |
|---|---|
| `open_app.py` | Launch applications |
| `computer_settings.py` | Change supported computer settings and window behavior |
| `computer_control.py` | Perform direct mouse and keyboard operations |
| `desktop.py` | Manage desktop-related operations |
| `file_controller.py` | Work with files and directories |
| `browser_control.py` | Interact with a supported browser |
| `screen_processor.py` | Capture and analyze screen or camera input |

Actions are exposed to the model through tool declarations. The model can request a tool, but the Python runtime is responsible for validating and executing that request.

### 4. Memory system

The `memory/` directory is responsible for maintaining useful context between interactions.

The current memory flow includes:

1. Receiving the user's message and the assistant's response.
2. Evaluating whether the interaction contains information worth retaining.
3. Extracting candidate information through the configured AI provider.
4. Updating the local memory store.
5. Formatting stored information for later use in the system prompt.

Memory is intended to preserve relevant context, not to archive every conversation indiscriminately.

### 5. Vision

The vision module is separated from ordinary computer control.

Its purpose is to provide visual context when the operator asks the assistant to inspect the screen or use a supported camera input.

The current tool interface supports a visual request with an input mode and a natural-language instruction. The vision implementation is responsible for obtaining the image, processing it, and returning an interpretation.

The assistant must not claim to see the screen when no visual input has actually been captured and processed.

### 6. GUI

The graphical interface provides the operator with a visible control surface.

Its responsibilities include presenting the assistant's state, showing interaction logs, and exposing basic controls such as muting.

The interface is separate from the reasoning provider. This makes it possible to evolve the visual identity without rewriting the model integration.

---

## Current capabilities

The current implementation is built around a live Gemini model session and a set of Python action modules.

| Capability | Current implementation |
|---|---|
| Live AI session | Gemini Live integration |
| Voice input | Microphone stream through `sounddevice` |
| Voice output | Audio stream returned by the live model |
| Tool calling | Function declarations and runtime dispatch |
| Application launch | `open_app` |
| Computer settings | `computer_settings` |
| Mouse and keyboard | `computer_control` |
| Desktop operations | `desktop_control` |
| File operations | `file_controller` |
| Browser operations | `browser_control` |
| Visual input | `screen_process` |
| Context memory | `memory_manager` |
| GUI | Local Electron-tree interface |

Capabilities depend on the modules, operating-system permissions, provider availability, and configuration present in the current installation.

## Technology stack

- **Python** — application runtime and module implementation.
- **Google Gen AI SDK** — model communication.
- **Gemini Live** — real-time multimodal interaction.
- **SoundDevice** — microphone capture and audio playback.
- **Asyncio** — asynchronous session and task orchestration.
- **Threading** — coordination between the interface and runtime.
- **Tkinter-based interface** — local graphical interaction, through the project's UI module.

The exact dependency versions should be pinned in a project dependency file as the implementation stabilizes.

---

## Installation

### Requirements

- Windows or another operating system supported by the action modules.
- Python version compatible with the installed dependencies.
- A working microphone and audio output device for voice interaction.
- Internet access for the hosted AI provider.
- A Gemini API key.

### 1. Clone the repository

```bash
git clone <REPOSITORY_URL>
cd Electron-tree
```

Replace `<REPOSITORY_URL>` with the repository address.

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Install the packages used by the project:

```bash
pip install google-genai sounddevice
```

Additional dependencies may be required by the GUI and individual action modules. Install those according to the imports in the modules included in your checkout.

### 4. Configure the API key

Create `config/api_keys.json`:

```json
{
  "gemini_api_key": "YOUR_GEMINI_API_KEY"
}
```

Do not commit this file or publish API keys.

### 5. Configure the system prompt

Edit:

```text
core/prompt.txt
```

This file defines Electron-tree's identity, communication style, operating rules, and tool-use behavior.

### 6. Run

```bash
python main.py
```

---

## Configuration

The current runtime reads its main configuration from:

| Path / setting | Purpose |
|---|---|
| `config/api_keys.json` | Provider credentials |
| `core/prompt.txt` | System instructions |
| `LIVE_MODEL` in `main.py` | Live model identifier |
| Audio constants in `main.py` | Sample rates, channels, and chunk size |
| `face.png` | Interface image used at startup |

Keep secrets outside source control. For a public repository, provide an example configuration file with placeholder values rather than real credentials.

---

## Development principles

### Modularity

A module should have one clear responsibility. New capabilities should be added under the appropriate directory rather than expanding `main.py` indefinitely.

### Explicit tool contracts

Every model-callable action should have:

- A unique tool name.
- A concise description.
- A defined parameter schema.
- Input validation.
- Predictable return values.
- Error handling.

### Separation of concerns

The model decides what it wants to do; the runtime dispatches the request; the action performs the operation; and the result is returned to the model.

### Honest system state

Electron-tree must distinguish between:

- An action requested.
- An action currently running.
- An action completed successfully.
- An action that failed.

The assistant should never report success merely because a tool was called.

### Extensibility

Future providers, models, memory strategies, and action modules should be integrated through defined interfaces rather than hard-coded dependencies wherever possible.

---

## Security considerations

Electron-tree can interact with the local computer. This makes security and predictable behavior essential.

- Keep API keys out of Git.
- Validate tool parameters before execution.
- Apply safeguards to file deletion and other destructive operations.
- Avoid executing arbitrary commands from untrusted model output.
- Request confirmation for sensitive or irreversible operations.
- Handle provider failures without exposing secrets.
- Keep logs free of credentials and private data.
- Review third-party modules before enabling them.

A natural-language instruction is not, by itself, a security permission.

---

## Roadmap

The following items represent development directions, not necessarily completed features.

- [x] Modular action dispatch in the central runtime
- [x] Live model connection
- [x] Microphone and audio playback pipeline
- [x] Basic computer-control modules
- [x] Dedicated visual-processing entry point
- [x] Memory extraction and update flow
- [ ] Extract runtime orchestration from `main.py`
- [ ] Standardize action interfaces and result objects
- [ ] Add automated tests for action modules
- [ ] Add provider abstraction and model selection
- [ ] Improve memory retrieval and context ranking
- [ ] Add permission levels for sensitive actions

---

## Project status

Electron-tree is an experimental project under active development.

The current focus is establishing a stable, modular assistant foundation: live interaction, tool orchestration, computer actions, visual input, memory, and a clean separation between the core and its capabilities.

Specialized model orchestration and advanced model lifecycle features remain future development goals until their implementations and evaluation results are available in the repository.

## Philosophy

Electron-tree is built around a simple idea:

**An intelligent system should not be defined by how many features it claims to have, but by how well its components work together.**

The core provides coordination. The modules provide capabilities. The operator remains in control.

---

<div align="center">

**ELECTRON-TREE**

*Intelligence in operation.*

Developed by **Kauan Cybis**

</div>
