# Agile Metrics

A Python project to track and visualize agile metrics — operational and strategic — from a Jira dataset.

Built as a personal learning project to deepen Python and data analysis skills in a product management context.

---

## Metrics covered

### Velocity
Average number of story points delivered per sprint.
Helps the team and stakeholders understand the team's delivery capacity over time.

### Cycle Time
Average time between when a ticket is started and when it is delivered.
Measures the fluidity of the delivery flow and helps identify bottlenecks.

### Lead Time
Average time between when a ticket is created and when it is delivered.
Measures the overall responsiveness of the team from idea to production.

### Sprint Completion Rate
Ratio between committed tickets at the start of a sprint and tickets actually delivered.
Measures the team's ability to meet its commitments and identifies over-engagement patterns.

### Work In Progress (WIP)
Number of tickets actively in progress but not completed at the end of each sprint.
Helps identify bottlenecks and flow inefficiencies.

### Throughput
Number of tickets delivered per week, regardless of story points.
A flow-based metric that complements velocity for more reliable forecasting.

### Monte Carlo Forecasting
Probabilistic simulation based on historical throughput data.
Answers the question: "Given a backlog of N tickets, what is the probability of delivering everything within X sprints?"
Returns delivery forecasts at 50%, 85%, and 95% confidence levels.

---

## Dataset

The project works from a single issues file — one row per ticket — compatible with both a Jira CSV export and the Jira REST API v3.

A fake data generator script (`src/generate_fake_jira.py`) is provided to create a realistic dataset that can be imported into a Jira instance for testing purposes.

You have the possibility to choose the number of tickets you want to create and their distribution.

The result will be a jira_fake_data.csv in /data

> **Cycle Time limitation:** Cycle Time calculation requires ticket-level transition dates (e.g. when a ticket moved to "In Progress"). These are only available via Jira plugins that expose transition timestamps as custom fields. If `in_progress_date` is left empty in `config.yml`, Cycle Time will not be calculated and a message will be displayed. Lead Time is always available as it relies on `Created` and `Resolved` dates, which are standard Jira fields.

---

## Jira API integration

The project supports live data fetching from a Jira Cloud instance via the REST API v3.

Set `datasource: "jira"` in `config.yml` to use live data instead of a local CSV.

Configure your credentials in a `.env` file at the root of the project (never committed):
JIRA_URL=https://your-instance.atlassian.net
JIRA_EMAIL=your-email@example.com
JIRA_API_TOKEN=your-api-token

Generate your API token at: https://id.atlassian.com/manage-profile/security/api-tokens

---

## Configuration

The project uses a `config.yml` file to map column names and file paths to the dataset. This makes the code agnostic to the dataset structure — to use it with a different Jira export, simply update `config.yml` without touching the source code.

```yaml
datasource: "csv"  # "csv" or "jira"

jira:
  project_key: "SF"

dataset:
  issues_file: "data/jira_fake_data.csv"

columns:
  status: "Status"
  sprint: "Sprint"
  story_points: "story_points"
  # ... see config.yml for full list

sprint:
  sprint_length_days: 14

monte_carlo:
  backlog_size: 50
  simulations: 10000
```

The `columns` section maps generic key names used in the code to the actual column names in your dataset. To plug in a different data source, update the values without touching the source code.

---

## Run with Docker

The project can be built and run in a container, without installing Python or any dependencies locally.

### Build the image

```
docker build -t agile-metrics .
```

### Run the container

```
docker run --env-file .env -v ${PWD}/reports:/apps/agile-metrics/reports agile-metrics
```

- `--env-file .env` injects your Jira credentials into the container at runtime — the `.env` file itself is never copied into the image (see `.dockerignore`).
- `-v ${PWD}/reports:/apps/agile-metrics/reports` mounts your local `reports/` folder into the container, so the generated report (`report.txt` and `report.pdf`) persists on your machine after the container exits, in a dated subfolder.

> Rebuild the image (`docker build`) after any code change. A container always runs the code exactly as it was at build time, not your current working directory.

---

## Tech stack

- Python 3.x
- pandas
- matplotlib
- numpy
- pyyaml
- requests
- python-dotenv
- jinja2 (PDF templating)
- weasyprint (PDF export)
- Docker

---

## Project structure

```
agile-metrics/
├── charts/             # Generated visualizations
├── data/               # Raw dataset (not versioned)
├── reports/            # (not versioned)
├── src/                # Source code
│   ├── __init__.py
│   ├── completion_rate.py
│   ├── cycle_time.py
│   ├── generate_fake_jira.py
│   ├── generate_pdf.py
│   ├── jira_client.py
│   ├── lead_time.py
│   ├── monte_carlo.py
│   ├── pipeline.py
│   ├── throughput.py
│   ├── velocity.py
│   └── work_in_progress.py
├── templates/           # Jinja2 template for the PDF report
│   ├── report.html
│   └── report.css
├── tests/                # Unit tests
│   ├── __init__.py
│   ├── fixtures.py
│   ├── test_completion_rate.py
│   ├── test_cycle_time.py
│   ├── test_lead_time.py
│   ├── test_monte_carlo.py
│   ├── test_throughput.py
│   ├── test_velocity.py
│   └── test_work_in_progress.py
├── config.yml          # Dataset configuration
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

---

## Roadmap

- [x] Velocity
- [x] Cycle Time
- [x] Lead Time
- [x] Sprint Completion Rate
- [x] Work In Progress
- [x] Throughput
- [x] Monte Carlo Forecasting
- [x] Dockerization
- [X] Unit testing
- [X] Jira API integration

---

## About

This project is part of my continuous learning path as a Product Owner and Agile Coach.
It reflects my interest in data-driven product management and the use of AI-assisted development.