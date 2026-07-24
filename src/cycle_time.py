import pandas as pd
import matplotlib.pyplot as plt
import yaml

def load_config(config_path='config.yml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def calculate_cycle_time(df_issues, cols):
    """
    Calcule le cycle time par sprint.
    Retourne un DataFrame avec sprint_id, sprint_name et cycle_time.
    """
    if cols.get('in_progress_date'):
        df = df_issues.copy()
        df[cols['in_progress_date']] = pd.to_datetime(df[cols['in_progress_date']], format='mixed', dayfirst=True)
        df[cols['resolved']] = pd.to_datetime(df[cols['resolved']], format='mixed', dayfirst=True)
        df['cycle_time'] = (
            df[cols['resolved']] - df[cols['in_progress_date']]
        ).dt.days
        df_done = df[df[cols['status']] == cols['status_done_value']]
        cycle_time_by_sprint = df_done.groupby(cols['sprint'])['cycle_time'].mean().reset_index()
        cycle_time_by_sprint.columns = ['sprint', 'cycle_time']
        return cycle_time_by_sprint
    else :
        print("Cycle Time non calculable : in_progress_date non configuré.")
        return None


def calculate_average_cycle_time(cycle_time):
    """
    Calcule le cycle time moyen à partir du DataFrame de cycle time.
    """
    avg_cycle_time = cycle_time['cycle_time'].mean()
    return avg_cycle_time

def vizualize_cycle_time(cycle_time, avg_cycle_time):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(cycle_time['sprint'], cycle_time['cycle_time'], color='darkorange')
    ax.axhline(y=avg_cycle_time, color='red', linestyle='--', label=f'Moyenne : {avg_cycle_time:.1f} jours')
    ax.set_title('Cycle Time par sprint', fontsize=14)
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Durée (jours)')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('charts/cycle_time.png')
    plt.show()

if __name__ == "__main__":
    config = load_config()
    cols = config['columns']
    dataset = config['dataset']

    df_issues = pd.read_csv(dataset['issues_file'])

    cycle_time = calculate_cycle_time(df_issues, cols)

    if cycle_time is not None:
        avg_cycle_time = calculate_average_cycle_time(cycle_time)
        print("=== CYCLE TIME PAR SPRINT ===")
        print(cycle_time)
        print(f"\nCycle Time moyen : {avg_cycle_time:.1f} jours")
        vizualize_cycle_time(cycle_time, avg_cycle_time)
        print("\nGraphique sauvegardé dans charts/cycle_time.png")
