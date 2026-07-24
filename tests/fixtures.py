import pandas as pd

import pandas as pd

def make_issues_df():
    """
    Crée un DataFrame de test avec des données connues.
    Structure basée sur un export Jira ticket par ticket.
    """
    return pd.DataFrame({
        'Issue key': ['SF-1', 'SF-2', 'SF-3', 'SF-4', 'SF-5', 'SF-6'],
        'Summary': ['US #1', 'US #2', 'Task #1', 'Bug #1', 'US #3', 'Task #2'],
        'Issue Type': ['Story', 'Story', 'Task', 'Bug', 'Story', 'Task'],
        'Status': ['Done', 'Done', 'Done', 'In Progress', 'Testing', 'Done'],
        'Created': pd.to_datetime([
            '2026-05-01T00:00:00.000+0200',
            '2026-05-02T00:00:00.000+0200',
            '2026-05-03T00:00:00.000+0200',
            '2026-05-04T00:00:00.000+0200',
            '2026-05-05T00:00:00.000+0200',
            '2026-05-06T00:00:00.000+0200',
        ], utc=True),
        'Resolved': pd.to_datetime([
            '2026-05-21T10:00:00.000+0200',
            '2026-05-22T10:00:00.000+0200',
            '2026-05-23T10:00:00.000+0200',
            None,
            None,
            '2026-06-05T10:00:00.000+0200',
        ], utc=True),
        'story_points': [3.0, 5.0, 2.0, 1.0, 3.0, 2.0],
        'Sprint': ['SCRUM Sprint 0', 'SCRUM Sprint 0', 'SCRUM Sprint 0',
                   'SCRUM Sprint 1', 'SCRUM Sprint 1', 'SCRUM Sprint 1'],
    })