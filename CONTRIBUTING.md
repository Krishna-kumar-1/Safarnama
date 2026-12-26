# Contributing to Safarnama

Thanks for your interest in Safarnama, the Indian Railways multi-modal route finder. This guide covers local setup, running the test suite, and how to propose changes.

## Local setup

```bash
git clone https://github.com/Krishna-kumar-1/Safarnama.git
cd Safarnama
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. Every key is optional; the README lists what each one turns on.

Start the app:

```bash
python run.py
```

Then open http://127.0.0.1:5000 in your browser.

Alternatives:

- **Codespaces:** the repo ships a `.devcontainer` config that installs the requirements and starts the server on port 5000.
- **Docker:** a `Dockerfile` is included for containerized runs.

## Running the tests

```bash
pip install pytest
python -m pytest -q
```

The suite covers route-engine edge cases, timetable parsing, live-status mocks, assistant behavior, and the encrypted data vault. Please make sure it passes before opening a pull request, and add tests when you change routing, parsing, or data-handling behavior.

## Project layout

| Path | What lives there |
| --- | --- |
| `app.py`, `run.py` | Flask API and the local launcher |
| `src/route_engine.py` | Graph search, timetable replay and ranking |
| `src/chart_vacancy.py` | Khali Seat: chart provider, route order and the seat planner |
| `src/ntes_engine.py`, `src/railkit_client.py`, `src/rapidapi_client.py` | Running ladder and live providers |
| `src/assistant_engine.py` | Hindi, English and Hinglish parser, Gemini |
| `src/data_loader.py`, `src/vault.py` | Timetable loading, station fixes, encrypted vault |
| `static/` | Web app |
| `tests/` | Unit tests |
| `android/` | Android shell; the `build-apk` workflow builds the APK |

One rule for live data: if a provider does not answer, leave the field empty and say so. Never fill it with a default such as "On Time".

## Working with data

- `refresh_data.py` regenerates the timetable datasets.
- `tools/build_open_data.py` rebuilds stations, running order and the rail map from DataMeet (CC0).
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
