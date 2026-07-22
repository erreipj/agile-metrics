import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Seed pour reproductibilité
random.seed(42)
np.random.seed(42)

# Paramètres
N_ISSUES = 100  # Nombre de tickets à générer

# Distributions
ISSUE_TYPES = random.choices(
    ['Story', 'Task', 'Bug'],
    weights=[60, 25, 15],
    k=N_ISSUES
)

STATUSES = random.choices(
    ['Done', 'In Progress', 'Testing', 'To Do'],
    weights=[75, 10, 10, 5],
    k=N_ISSUES
)

STORY_POINTS = random.choices(
    [1.0, 2.0, 3.0, 5.0, 8.0, 13.0],
    weights=[20, 20, 20, 20, 10, 10],
    k=N_ISSUES
)

SPRINTS = ['SCRUM Sprint 0', 'SCRUM Sprint 1', 'SCRUM Sprint 2', 'SCRUM Sprint 3']

# Plages de dates de résolution par sprint
SPRINT_RESOLVED_RANGES = {
    'SCRUM Sprint 0': (datetime(2026, 5, 21), datetime(2026, 6, 4)),
    'SCRUM Sprint 1': (datetime(2026, 6, 4), datetime(2026, 6, 18)),
    'SCRUM Sprint 2': (datetime(2026, 6, 18), datetime(2026, 7, 2)),
    'SCRUM Sprint 3': (datetime(2026, 7, 2), datetime(2026, 7, 16)),
}

def random_date(start, end):
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))

def format_date(dt):
    if dt is None:
        return ''
    return dt.strftime('%d/%m/%Y %I:%M %p')

rows = []

for i in range(N_ISSUES):
    n = i + 1
    issue_type = ISSUE_TYPES[i]
    status = STATUSES[i]
    sprint = random.choice(SPRINTS)
    story_points = STORY_POINTS[i]

    # Summary
    if issue_type == 'Story':
        summary = f'US #{n}'
    elif issue_type == 'Bug':
        summary = f'BUG #{n}'
    else:
        summary = f'Task #{n}'

    # Dates
    created = random_date(datetime(2026, 5, 1), datetime(2026, 5, 16))

    if status == 'Done':
        start, end = SPRINT_RESOLVED_RANGES[sprint]
        resolved = random_date(start, end)
        updated = resolved
    else:
        resolved = None
        updated = created

    # Resolution
    resolution = 'Done' if status == 'Done' else ''

    # Status Category
    if status == 'To Do':
        status_category = 'To Do'
    elif status in ['In Progress', 'Testing']:
        status_category = 'In Progress'
    else:
        status_category = 'Done'

    # Status Category Changed
    status_category_changed = format_date(resolved) if status == 'Done' else ''

    row = {
        'Summary': summary,
        'Issue key': f'SCRUM-{n}',
        'Issue id': 10039 + i,
        'Issue Type': issue_type,
        'Status': status,
        'Project key': 'SCRUM',
        'Project name': 'Test_report',
        'Project type': 'software',
        'Project lead': 'P Jdnd',
        'Project lead id': '5bfd55cdd272d71605b87da9',
        'Project description': '',
        'Priority': '',
        'Resolution': resolution,
        'Assignee': '',
        'Assignee Id': '',
        'Reporter': 'P Jdnd',
        'Reporter Id': '5bfd55cdd272d71605b87da9',
        'Creator': 'P Jdnd',
        'Creator Id': '5bfd55cdd272d71605b87da9',
        'Created': format_date(created),
        'Updated': format_date(updated),
        'Last Viewed': '',
        'Resolved': format_date(resolved),
        'Due date': '',
        'Votes': '',
        'Description': '',
        'Environment': '',
        'Watchers': 'P Jdnd',
        'Watchers Id': '5bfd55cdd272d71605b87da9',
        'Original estimate': '',
        'Remaining Estimate': '',
        'Time Spent': '',
        'Work Ratio': '',
        'Σ Original Estimate': '',
        'Σ Remaining Estimate': '',
        'Σ Time Spent': '',
        'Security Level': '',
        'Custom field (Development)': '',
        'Custom field (Issue color)': '',
        'Custom field (Rank)': '',
        'Sprint': sprint,
        'Custom field (Start date)': '',
        'Custom field (Story point estimate)': story_points,
        'Custom field (Team)': '',
        'Custom field (Vulnerability)': '',
        'Parent': '',
        'Parent key': '',
        'Parent summary': '',
        'Status Category': status_category,
        'Status Category Changed': status_category_changed,
    }
    rows.append(row)

df = pd.DataFrame(rows)
df.to_csv('/mnt/user-data/outputs/jira_fake_data.csv', index=False, encoding='utf-8-sig')
print(f"Fichier généré : {len(df)} tickets")
print(f"\nRépartition Issue Type :\n{df['Issue Type'].value_counts()}")
print(f"\nRépartition Status :\n{df['Status'].value_counts()}")
print(f"\nRépartition Sprint :\n{df['Sprint'].value_counts()}")
print(f"\nRépartition Story Points :\n{df['Custom field (Story point estimate)'].value_counts().sort_index()}")