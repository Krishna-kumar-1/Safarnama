# Contributing to Safarnama

Thanks for your interest in Safarnama, the Indian Railways multi-modal route finder. This guide covers local setup, running the test suite, and how to propose changes.

## Local setup

```bash
git clone https://github.com/Krishna-kumar-1/Safarnama.git
cd Safarnama
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. The only key is optional:

- `GEMINI_API_KEY` — enables the AI travel assistant (Google Gemini). Without it, route search, live status, and maps still work; the assistant reports that it is not configured.

Start the app:

```bash
python run.py
```

Then open http://127.0.0.1:5000 in your browser.

Alternatives:

- **Devcontainer / Codespaces:** the repo ships a `.devcontainer` config; `tools/start-app.sh` installs dependencies and starts the server on port 5000.
- **Docker:** a `Dockerfile` is included for containerized runs.

## Running the tests

```bash
python -m unittest discover tests
```

The suite covers route-engine edge cases, timetable parsing, live-status mocks, assistant behavior, and the encrypted data vault. Please make sure it passes before opening a pull request, and add tests when you change routing, parsing, or data-handling behavior.

## Project layout

| Path | What lives there |
| --- | --- |
| `app.py`, `run.py` | Flask application entry points |
| `src/route_engine.py` | NetworkX graph construction and multi-criteria Dijkstra routing |
| `src/data_loader.py`, `src/train_service.py` | Timetable loading and train/station lookups |
| `src/live_status.py` | Live NTES running-status client |
| `src/assistant.py`, `src/voice.py` | Gemini assistant and voice interaction |
| `src/security.py`, `src/crypto_utils.py` | Encrypted data vault (AES-256) |
| `static/` | Leaflet map dashboard and PWA assets |
| `data/` | Bundled timetable data (12,466 trains, 1,894 stations) |
| `tests/` | Unit tests |
| `android/` | Android wrapper; the APK is built by the `build-apk` workflow |

## Working with data

- `refresh_data.py` regenerates the timetable datasets.
- `protect_data.py` encrypts the data vault; never commit a decrypted vault or any `.env` file.
- If a change alters bundled data, say so in the pull request and name the source the new data came from.

## Pull requests

1. Branch from `main` with a short, descriptive name.
2. Keep changes focused — one fix or feature per pull request.
3. Run the test suite and note the result in the description.
4. Describe what changed, why, and how you verified it (for UI changes, a screenshot helps).
5. Do not commit secrets, API keys, or personal data.

## Reporting issues

Open an issue with the route or feature involved, the steps to reproduce, what you expected, and what happened instead. For live-status problems, include the train number and the time you checked — live data changes minute to minute.

## License

Safarnama is released under the MIT License; see [LICENSE](LICENSE).
