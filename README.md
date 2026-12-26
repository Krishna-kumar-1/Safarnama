<div align="center">

<img src="assets/hero.webp" width="100%" alt="A yellow station board reading Safarnama beside a glowing 3D map of India's railway lines with trains moving along them" />

<h3>Find the train. Find the change. Find the empty berth.</h3>

An Indian Railways journey planner that searches real departure times,<br/>
draws the route on the rail map, and shows which berths stay empty after the chart is made.

[![Tests](https://github.com/Krishna-kumar-1/Safarnama/actions/workflows/tests.yml/badge.svg)](https://github.com/Krishna-kumar-1/Safarnama/actions/workflows/tests.yml)
[![Android APK](https://github.com/Krishna-kumar-1/Safarnama/actions/workflows/build-apk.yml/badge.svg)](https://github.com/Krishna-kumar-1/Safarnama/actions/workflows/build-apk.yml)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3-000000?logo=flask&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-graph_search-2C7FB8)
![Gemini](https://img.shields.io/badge/Gemini-voice_and_chat-8E75B2?logo=googlegemini&logoColor=white)
![Leaflet](https://img.shields.io/badge/Leaflet-1.9-199900?logo=leaflet&logoColor=white)

[**Khali Seat**](#khali-seat) &nbsp;·&nbsp; [**Route planner**](#route-planner) &nbsp;·&nbsp; [**Architecture**](#architecture) &nbsp;·&nbsp; [**Run it**](#run-it) &nbsp;·&nbsp; [**API**](#api) &nbsp;·&nbsp; [**Data**](#data)

</div>

<br/>

## Khali Seat

When a reservation chart is made, some berths are empty for only part of the route. Berth B2-34 may be free from Dhanbad to Sasaram, because its passenger boards at Sasaram. Nobody tells the passengers standing in the aisle.

Safarnama reads the prepared chart, places every vacant berth on the train's route, and works out how to cover your trip with them. If no single berth is free all the way, it finds the plan with the **fewest seat changes** and tells you where to move.

<img src="assets/khali-seat.webp" width="100%" alt="The Khali Seat page: a sample chart, a plan that joins berth B2-34 and berth B4-17 at Sasaram, and the slip to show the TTE" />

<sub>The recording uses the built-in sample chart, which is labelled as a sample everywhere it appears.</sub>

**How the plan is found.** Each vacant berth is an interval on the ordered list of stations. Standing at station $p$, take the berth that is free now and stays free the longest:

```math
b^{*}(p) = \arg\max_{b \,:\, \text{from}(b) \le p < \text{to}(b)} \text{to}(b)
```

Move to the end of that berth and repeat. This greedy step is optimal for covering a line with intervals, and a test compares it with brute force on 300 random charts. Ties go to the same coach, then to a lower berth. Classes are never mixed, and a stretch with nothing free is reported as a gap.

**Rules it respects.** Only the TTE can allot a berth, and you need a valid ticket. The page gives you a slip to show the TTE, in Hindi or English. It does not book or hold anything.

<br/>

## Route planner

<img src="assets/route.webp" width="100%" alt="Three options from Dhanbad to Kanpur with the route drawn on the rail map" />

The timetable becomes a directed graph: **144,745 train legs between 1,887 stations, from 12,466 trains**. Two ideas separate a useful answer from a merely short path.

**A change of train has a price.** The search weight of an edge is more than its running time $t$:

```math
w(e) = t(e) + 90 + 240 \cdot \mathbb{1}[\text{2016 timing}]
```

Without the 90 minutes, a chain of six short locals beats one express. The last term lets a current train win over one whose timing was last published in 2016. Dijkstra gives the fastest and cheapest paths, and Yen's algorithm the next best ones.

**The clock decides, not the graph.** Each candidate is replayed against the timetable: wait for the next departure, allow 20 minutes to change, and check that the train runs that day. Running days count from the train's *origin*. A train that leaves Howrah on Saturday evening picks up at Kanpur on **Sunday** morning:

```math
\text{runs on } d \iff \text{weekday}(d - k) \in D
```

Here $D$ is the set of running days and $k$ the number of days since the train left its origin.

Plans that are no better than another in time, changes and fare are dropped, so every option on the screen is a real alternative.

<br/>

<img src="assets/phones.webp" width="100%" alt="Safarnama on a phone: the home page, the route map, a seat plan and the slip for the TTE in Hindi" />

### Also inside

| Feature | What it does |
|:--|:--|
| **Map** | Route snapped to OpenStreetMap railway tracks. India's rail network is built in, so the map works with no internet. |
| **Spot your train** | Halt-by-halt ladder. Live position, delays and platforms with a data key, the timetable without one. |
| **Assistant** | Ask by voice or text in Hindi, English or Hinglish: *"12307 mein Dhanbad se Kanpur khali seat hai kya"*. Gemini answers open questions; a local parser handles routes, dates and trains without it. |
| **Flexible dates** | Compares up to 5 days either side for a direct train or fewer changes. |
| **Small stations** | 8,990 stations are searchable. If no train in the timetable stops at yours, you get the three nearest that are served. |
| **Old names work** | Mughalsarai finds Pt. Deen Dayal Upadhyaya Jn, and `ALD` finds `PRYJ`. |

<br/>

## Architecture

```mermaid
flowchart LR
  subgraph Client
    W["Web app (PWA)<br/>planner, live portal, map"]
    A["Android app<br/>WebView"]
  end
  subgraph Server["Flask API"]
    R["Route engine<br/>Dijkstra, Yen, timetable replay"]
    K["Khali Seat<br/>interval planner"]
    N["Running ladder"]
    G["Assistant<br/>slot parser"]
  end
  subgraph Data
    V[("AES-256-GCM vault<br/>timetable, stations, rail map")]
  end
  subgraph Providers["Live providers (your keys)"]
    P1["RailKit SDK"]
    P2["RapidAPI irctc1"]
    P3["irctc.dev charts"]
    P4["Gemini"]
  end
  W --> Server
  A --> Server
  R --> V
  N --> V
  K --> V
  K --> P3
  N --> P1 -. "if it fails" .-> P2
  G --> R
  G --> P4
```

### What is live and what is not

Nothing on the screen is invented. When a provider does not answer, the field stays empty and the page says why.

| Feature | Without any key | With a key |
|:--|:--|:--|
| Route search, map, timetable, assistant for routes | Works | Works |
| Running position, delay, platform | Timetable only, marked "not live" | RailKit, then RapidAPI |
| PNR, seat availability, station board, cancelled trains | Not available | RailKit (PNR and station board also try RapidAPI) |
| Khali Seat | Sample chart and a link to IRCTC's own chart page | irctc.dev |

<br/>

## Run it

```bash
git clone https://github.com/Krishna-kumar-1/Safarnama.git
cd Safarnama
pip install -r requirements.txt
python run.py            # http://localhost:5000
```

On Windows you can double-click `start-app.bat`. With Docker:

```bash
docker build -t safarnama .
docker run -p 5000:5000 --env-file .env safarnama
```

<details>
<summary><b>API keys</b> (all optional)</summary>

<br/>

Copy `.env.example` to `.env` and fill in what you have. Never commit `.env`.

| Variable | Turns on | Where to get it |
|:--|:--|:--|
| `GEMINI_API_KEY` | Open questions in the assistant | [Google AI Studio](https://aistudio.google.com/) |
| `RAILKIT_API_KEYS` | Running status, PNR, seats, station board, cancellations | [railkit.in](https://www.railkit.in/dashboard) |
| `RAPIDAPI_KEYS` | Fallback for running status, PNR and station board | [RapidAPI irctc1](https://rapidapi.com/IRCTCAPI/api/irctc1) |
| `IRCTCDEV_API_KEY` | Real charts in Khali Seat | [irctc.dev](https://irctc.dev/) |
| `GOOGLE_MAPS_API_KEY` | Google map layers | [Google Cloud](https://console.cloud.google.com/google/maps-apis/) |

These are independent services with their own terms and prices. None of them is run by Indian Railways or IRCTC.

</details>

<details>
<summary><b>Android app</b></summary>

<br/>

The app is a native shell around the web app: voice permission, pull to refresh, back-button handling, and links to IRCTC or NTES opened in your browser. It needs a running Safarnama server and asks for its address the first time it opens.

GitHub Actions builds the APK on every change under `android/` and attaches it to the [latest release](https://github.com/Krishna-kumar-1/Safarnama/releases).

</details>

<br/>

## API

```bash
curl "http://localhost:5000/api/route?source=DHN&destination=CNB&date=2026-12-28&time=08:00"
```

| Endpoint | Returns |
|:--|:--|
| `GET /api/route?source&destination&date&time&flexible&days` | Ranked plans with clock times, changes, distance and estimated fares |
| `GET /api/chart/vacant-seats?train&from&to&date&class` | Vacant berths and the plan with the fewest seat changes (`sample=1` for the sample chart) |
| `GET /api/ntes/track/<train>` | Halt-by-halt ladder; `is_live` says which kind |
| `GET /api/ntes/trains-between?source&destination` | Direct trains |
| `GET /api/stations`, `/api/stations/<code>`, `/api/directory?q` | Served stations, one station, search of the full directory |
| `GET /api/network` | India's railway lines as polylines, gzipped |
| `POST /api/assistant/chat` | Reply and the action to take |

<br/>

## Data

| Source | Used for | Licence |
|:--|:--|:--|
| Public timetable listings (IndiaRailInfo) and the RailRadar API | Trains, halts, clock times, running days | Collected by the author; kept encrypted, not offered for download |
| [DataMeet railways](https://github.com/datameet/railways) | 8,990 stations, running order of 5,208 trains, rail map | CC0 |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Track geometry | ODbL |

**Checks.** The timetable was compared with [RailGrid India](https://github.com/134shubhamyadav/railgrid-india)'s snapshot of 15 December 2026. That snapshot was used for checking only; none of its timetable is included here.

| Check | Result |
|:--|:--|
| Departure time identical, 125,628 legs in both timetables | 95.3% |
| Running time exact to the minute, 105,407 legs with matching clock times | 99.9% |
| Day of boarding correct, 7,583 train and halt pairs | 99.9% |
| Trains whose timing is still the one published in 2016 | 3,468, marked in the app and ranked below current trains |

<details>
<summary><b>The encrypted vault</b></summary>

<br/>

The datasets are packed into `data/rail_data.vault`: a zip, encrypted with AES-256-GCM, with a key derived by PBKDF2-SHA256 (100,000 rounds) from a password. The server decrypts it in memory when it starts. The source files here are published in packed form; the author keeps the readable copy.

```bash
python protect_data.py status    # what is locked
python protect_data.py unlock    # owner: restore the readable files
python protect_data.py lock      # owner: lock everything before a push
```

</details>

<br/>

## Tests

```bash
pip install pytest
python -m pytest -q      # 99 tests
```

They cover the search, seasonal and weekday rules, boarding after midnight, the seat planner against brute force, provider errors, the vault, and one rule in particular: with no provider answering, no field may look like live data.

<details>
<summary><b>Project layout</b></summary>

```text
app.py                      Flask API
src/route_engine.py         graph search, timetable replay, ranking
src/chart_vacancy.py        Khali Seat: chart provider, route order, planner
src/ntes_engine.py          running ladder, live or timetable
src/railkit_client.py       live data with fallback and a 5-minute cache
src/assistant_engine.py     Hindi, English and Hinglish parser, Gemini
src/track_geometry.py       route snapped to railway tracks
src/data_loader.py          timetable, station fixes and renames
src/vault.py                encrypted datasets
static/                     web app, installable as a PWA
android/                    Android shell
tools/build_open_data.py    rebuilds the open-data layer from DataMeet
```

</details>

<br/>

## Limits

- Fares are estimates from distance and class. IRCTC has the exact fare.
- Most of the 12,466 trains are known end to end; 932 have their main halts too, so not every boarding point is searchable yet.
- The timetable is a snapshot. Before you travel, confirm on [NTES](https://enquiry.indianrail.gov.in/mntes/).

<br/>

---

<div align="center">

Built by [**Krishna Kumar**](https://github.com/Krishna-kumar-1) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/krishna-kumar012/) &nbsp;·&nbsp; [MIT licence](LICENSE)

<sub>An independent student project. Not affiliated with Indian Railways, IRCTC, CRIS or NTES.</sub>

</div>
