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

Data sourced from a public GitHub repository containing real Jira sprint data from 4 open source projects (Spring XD, Meso, Aurora, UserGrid): [AgileScrumSprintVelocityDataSet](https://github.com/RandulaKoralage/AgileScrumSprintVelocityDataSet).

> **Dataset limitations:** This dataset does not include individual ticket creation dates. As a result, Lead Time and Cycle Time are both approximated from sprint duration (start date to complete date). In a real Jira export, Lead Time would be calculated from ticket creation date to delivery date, and Cycle Time from the moment work starts on a ticket. The `lead_time.py` script supports both calculation modes — exact and approximate — depending on column availability in `config.yml`.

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

## Fake Jira data

The project allows you to create dumb data in order to import it in your Jira space.

You have the possibility to choose the number of tickets you want to create and their distribution.

The result will be a jira_fake_data.csv in /data

---

## Configuration

The project uses a `config.yml` file to map column names and file paths to the dataset. This makes the code agnostic to the dataset structure — to use it with a different Jira export, simply update `config.yml` without touching the source code.

```yaml
dataset:
  sprints_file: "data/Spring XD Sprints.csv"
  issues_file: "data/Spring XD Issues.csv"

columns:
  sprint_id: "sprintId"
  sprint_name: "sprintName"
  ...

monte_carlo:
  backlog_size: 50
  simulations: 10000
```

---

## Tech stack

- Python 3.x
- pandas
- matplotlib
- numpy
- pyyaml
- requests
- pytho-dotenv

---

## Project structure

```
agile-metrics/
├── charts/             # Generated visualizations
├── data/               # Raw dataset (not versioned)
├── src/                # Source code
│   ├── __init__.py
│   ├── completion_rate.py
│   ├── cycle_time.py
│   ├── generate_fake_jira.py
│   ├── jira_client.py
│   ├── lead_time.py
│   ├── monte_carlo.py
│   ├── pipeline.py
│   ├── throughput.py
│   ├── velocity.py
│   └── work_in_progress.py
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
- [ ] Dockerization
- [X] Unit testing
- [X] Jira API integration

---

## About

This project is part of my continuous learning path as a Product Owner and Agile Coach.
It reflects my interest in data-driven product management and the use of AI-assisted development.