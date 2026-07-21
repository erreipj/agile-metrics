import pandas as pd
import matplotlib.pyplot as plt
import yaml

def load_config(config_path='config.yml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def work_in_progress(df_sprints, cols):
    """
    Calcule le wip.
    """
    wip = df_sprints[[cols['sprint_name'], cols['issues_not_completed']]].copy()
    wip.columns = [cols['sprint_name'], 'wip']
    return wip

def avg_work_in_progress(avg_wip):
    """
    Calcule le wip moyen.
    """
    return avg_wip['wip'].mean()

def plot_work_in_progress(wip, avg_wip):
    """
    Génère et sauvegarde le graphique du wip.
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(wip['sprint_name'], wip['wip'], color='tomato')
    ax.axhline(y=avg_wip, color='red', linestyle='--', label=f'Moyenne : {avg_wip:.1f} tickets')
    ax.set_title('Work In Progress (tickets non terminés) par sprint', fontsize=14)
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Nombre de tickets')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('charts/work_in_progress.png')
    plt.show()
    print("\nGraphique sauvegardé dans charts/work_in_progress.png")

if __name__ == "__main__":
    config = load_config()
    cols = config['columns']
    dataset = config['dataset']

    df_sprints = pd.read_csv(dataset['sprints_file'])
    wip = work_in_progress(df_sprints, cols)
    avg_wip = avg_work_in_progress(wip)

    print("=== WORK IN PROGRESS PAR SPRINT ===")
    print(wip)
    print(f"\nWIP moyen : {avg_wip:.1f} tickets non terminés par sprint")

    plot_work_in_progress(wip, avg_wip)