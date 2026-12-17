# ViperStream – Capstone Prototype

## Project Overview

ViperStream is a desktop livestream management application developed by Viperware. It is designed to provide streamers with accessible, customizable, and reliable tools for managing livestream interactions.

This repository contains a reduced-scope prototype developed for a Systems Analysis and Design capstone assignment. The prototype demonstrates core application functionality without requiring access to external livestreaming accounts or private authentication credentials.

## Implemented Features

### Chat HUD
- Real-time chat overlay.
- Customizable appearance.
- Adjustable screen position.
- Position locking.
- Independent start and stop controls.

### Text-to-Speech (TTS)
- Automated speech generation using Kokoro.
- Multiple voice selections.
- Adjustable speech speed.
- Independent start and stop controls.
- Queued message processing.

### Settings Management
- General application settings.
- HUD customization settings.
- Text-to-speech settings.
- Broadcaster selection.
- Persistent JSON configuration.

### Demonstration Mode
- Two sample broadcaster profiles.
- Automatically generated simulated chat messages.
- Chat events generated every 10 seconds.
- Simultaneous HUD and TTS event processing.
- No livestreaming account required.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Primary programming language |
| PySide6 | Graphical user interface |
| Kokoro | Text-to-speech generation |
| SoundDevice | Audio playback |
| Requests | HTTP communication |
| Keyboard | Keyboard shortcut handling |
| JSON | Persistent configuration storage |
| Git | Version control |

## System Requirements

- Windows 10 or Windows 11.
- Python 3.12.
- Python package installer (pip).
- Audio output device for text-to-speech functionality.
- Internet connection for dependency installation and initial TTS model downloads.

## Installation

### 1. Download the Repository

Clone the repository using Git or download and extract the repository as a ZIP file.

### 2. Create a Virtual Environment

Open a terminal inside the project directory.

```powershell
python -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Launch ViperStream

Navigate to the parent directory containing the `Viperstream` project folder.

```powershell
python -m Viperstream.viperstream
```

The text-to-speech engine may require additional initialization time during its first launch while necessary model files are downloaded.

## Using the Application

1. Launch ViperStream.
2. Open the Settings pane.
3. Select one of the sample broadcasters under General Settings.
4. Open the HUD pane and start the chat HUD.
5. Open the TTS pane and start text-to-speech processing.
6. Wait for automatically generated demonstration messages.
7. Experiment with HUD and TTS customization settings.

Both the HUD and TTS components can operate independently or simultaneously.

Application settings are saved locally and restored when the application is restarted.

## Application Architecture

ViperStream uses a modular, event-driven architecture that separates interface components, event processing, configuration management, and core functionality.

```text
Simulated Chat Events
         |
         v
    Event Manager
         |
         v
     Chat Handler
         |
         v
     ViperStream
      /       \
     v         v
 Chat HUD     TTS
```

This architecture promotes maintainability, code reuse, and future application expansion.

## Project Structure

```text
Capstone/
├── config/
│   └── credentials_example.py
├── hud/
├── managers/
│   └── handlers/
├── panes/
│   ├── data/
│   └── setting_tabs/
├── tts/
├── .gitignore
├── README.md
├── requirements.txt
└── viperstream.py
```

## Security Features

The prototype implements credential protection to reduce the risk of sensitive information disclosure.

- Private authentication credentials are excluded from the repository.
- A sample credentials module contains non-sensitive placeholder values.
- Git ignore rules help prevent accidental publication of private credentials.
- Demonstration mode allows application functionality to be evaluated without authenticated access to live broadcaster data.

The prototype does not require users to provide personal login information or livestreaming credentials.

## Error Handling and Reliability

The application incorporates error-handling mechanisms and independent component management to improve reliability.

Configuration persistence allows users to retain their preferences between application sessions. The modular architecture also allows individual components to be maintained and improved without requiring a complete application redesign.

## Planned Future Features

The full ViperStream application is planned to include:

- Customizable livestream alerts.
- OBS Studio integration.
- Live broadcaster event processing.
- Customizable dashboard widgets.
- Expanded livestreaming platform support.
- SQLite configuration storage.
- Configuration backup and restoration.
- Secure account and licensing management.

These features are outside the scope of the capstone prototype.

## Project Status

**Working educational prototype**

This repository represents a limited-scope demonstration of ViperStream and is not intended to represent the complete production application.

## Developer

**William Schabel**  
Viperware

Developed as part of a Systems Analysis and Design capstone assignment.