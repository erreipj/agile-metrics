import requests
import os
from dotenv import load_dotenv

# Chargement des variables d'environnement
load_dotenv()

JIRA_URL = os.getenv('JIRA_URL')
JIRA_EMAIL = os.getenv('JIRA_EMAIL')
JIRA_API_TOKEN = os.getenv('JIRA_API_TOKEN')


def get_auth():
    """Retourne le tuple d'authentification Basic Auth."""
    return (JIRA_EMAIL, JIRA_API_TOKEN)


def test_connection():
    """
    Teste la connexion à l'API Jira.
    Retourne les infos du projet SCRUM si la connexion est OK.
    """
    url = f"{JIRA_URL}/rest/api/3/project/SF"
    response = requests.get(url, auth=get_auth())

    if response.status_code == 200:
        data = response.json()
        print(f"Connexion OK — Projet : {data['name']} ({data['key']})")
        return data
    else:
        print(f"Erreur {response.status_code} : {response.text}")
        return None

def get_issues(project_key='SF'):
    url = f"{JIRA_URL}/rest/api/3/search/jql"
    
    all_issues = []
    next_page_token = None

    while True:
        params = {
            'jql': f'project = {project_key} ORDER BY created ASC',
            'maxResults': 50,
            'fields': 'summary,issuetype,status,priority,created,resolutiondate,customfield_10016,customfield_10020'
        }

        # Ajout du token de pagination si disponible
        if next_page_token:
            params['nextPageToken'] = next_page_token

        response = requests.get(url, auth=get_auth(), params=params)

        if response.status_code != 200:
            print(f"Erreur {response.status_code} : {response.text}")
            break

        data = response.json()
        issues = data['issues']
        all_issues.extend(issues)
        print(f"Récupéré {len(all_issues)} tickets")

        if data.get('isLast', True):
            break

        next_page_token = data.get('nextPageToken')
        if not next_page_token:
            break

    return all_issues


def issues_to_dataframe(issues):
    """
    Convertit la liste de tickets Jira en DataFrame pandas.
    """
    import pandas as pd

    rows = []
    for issue in issues:
        fields = issue['fields']

        # Récupération du sprint
        sprint_field = fields.get('customfield_10020')
        sprint_name = None
        if sprint_field:
            sprint_name = sprint_field[0].get('name')

        rows.append({
            'issue_key': issue['key'],
            'summary': fields.get('summary'),
            'issue_type': fields['issuetype']['name'],
            'status': fields['status']['name'],
            'created': fields.get('created'),
            'resolved': fields.get('resolutiondate'),
            'story_points': fields.get('customfield_10016'),
            'sprint': sprint_name,
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    test_connection()
    issues = get_issues()
    df = issues_to_dataframe(issues)
    print(f"\n=== APERÇU DES DONNÉES ===")
    print(df.head(10))
    print(f"\nColonnes : {list(df.columns)}")
    print(f"Total : {len(df)} tickets")