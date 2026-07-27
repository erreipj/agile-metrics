import pandas as pd
import matplotlib.pyplot as plt
import yaml

def load_config(config_path='config.yml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)
    
    
def calculate_throughput(df_issues, cols, sprint_config):
    """
    Calculate the throughput per sprint
    Throughput = tickets Done per sprint / sprint length in weeks.
    Return a dataframe with two columns: sprint and throughput
    """
    sprint_length_days = sprint_config['sprint_length_days']

    done = df_issues[df_issues[cols['status']] == cols['status_done_value']]\
        .groupby(cols['sprint']).size().reset_index(name='tickets_done')

    done['throughput'] = (done['tickets_done'] / sprint_length_days * 7).round(1)
    done = done[[cols['sprint'], 'throughput']]
    done.columns = ['sprint', 'throughput']
    return done
   
    
def avg_throughput(df):
    return df['throughput'].mean()

def plot_throughput(cols, avg_throughput, throughput):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(throughput['sprint'], throughput['throughput'], color='steelblue')
    ax.axhline(y=avg_throughput, color='red', linestyle='--', label=f'Moyenne : {avg_throughput:.1f} tickets/semaine')
    ax.set_title('Throughput par sprint', fontsize=14)
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Tickets livrés par semaine')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('charts/throughput.png')
    plt.show()
    print("\nGraphique sauvegardé dans charts/throughput.png")

if __name__ == "__main__":
    config = load_config()
    cols = config['columns']
    dataset = config['dataset']
    sprint_config = config['sprint']    

    # Chargement des données
    df_issues = pd.read_csv(dataset['issues_file'])
    df_throughput = calculate_throughput(df_issues, cols, sprint_config)
    avg = avg_throughput(df_throughput)

    print("=== THROUGHPUT PAR SPRINT ===")
    print(df_throughput)
    print(f"\nThroughput moyen : {avg:.1f} tickets/semaine")
    plot_throughput(cols, avg, df_throughput)