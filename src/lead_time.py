import pandas as pd
import matplotlib.pyplot as plt
import yaml

def load_config(config_path='config.yml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)
    
    
def calculate_lead_time_exact(df_issues, cols):
    """
    Calculate the exact lead time per ticket
    For the calculation you the date in the columns created and resolved are needed
    Lead Time = resolution date - creation date
    """
    df = df_issues.copy()
    df[cols['created']] = pd.to_datetime(df[cols['created']], format='mixed', dayfirst=True)
    df[cols['resolved']] = pd.to_datetime(df[cols['resolved']], format='mixed', dayfirst=True)
    df['lead_time'] = (
        df[cols['resolved']] - df[cols['created']]
    ).dt.days
    df_done = df[df[cols['status']] == cols['status_done_value']]
    lead_time_by_sprint = df_done.groupby(cols['sprint'])['lead_time'].mean().reset_index()
    lead_time_by_sprint.columns = ['sprint', 'lead_time']
    return lead_time_by_sprint


def calculate_average_lead_time(lead_time_by_sprint):
    avg_lead_time = lead_time_by_sprint['lead_time'].mean()
    return avg_lead_time


def vizualization_lead_time(lead_time_by_sprint, avg_lead_time):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(lead_time_by_sprint['sprint'], lead_time_by_sprint['lead_time'], color='seagreen')
    ax.axhline(y=avg_lead_time, color='red', linestyle='--', label=f'Moyenne : {avg_lead_time:.1f} jours')
    ax.set_title('Lead Time moyen par sprint', fontsize=14)
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Durée (jours)')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('charts/lead_time.png')
    plt.show()


if __name__ == "__main__":
    config = load_config()
    cols = config['columns']
    dataset = config['dataset']

    df_issues = pd.read_csv(dataset['issues_file'])
    lead_time_by_sprint = calculate_lead_time_exact(df_issues, cols)

    avg_lead_time = calculate_average_lead_time(lead_time_by_sprint)
    
    print("=== LEAD TIME MOYEN PAR SPRINT ===")
    print(lead_time_by_sprint)
    print(f"\nLead Time moyen global : {avg_lead_time:.1f} jours")

    vizualization_lead_time(lead_time_by_sprint, avg_lead_time)
    print("\nGraphique sauvegardé dans charts/lead_time.png")