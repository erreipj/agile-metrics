import pandas as pd
import matplotlib.pyplot as plt
import yaml

def load_config(config_path='config.yml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)
    
    
def throughput(df_sprints, cols):
   df_sprints['throughput'] = (
    df_sprints[cols['completed_issues_count']] / df_sprints[cols['sprint_length']] * 7
).round(1)
   throughput = df_sprints[[cols['sprint_name'], 'throughput']].dropna()
   return throughput
   
    
def avg_throughput(df):
    return df['throughput'].mean()

def plot_throughput(cols, avg_throughput, throughput):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(throughput[cols['sprint_name']], throughput['throughput'], color='steelblue')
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

    # Chargement des données
    df_sprints = pd.read_csv(dataset['sprints_file'])
    df_throughput = throughput(df_sprints, cols)
    avg = avg_throughput(df_throughput)

    print("=== THROUGHPUT PAR SPRINT ===")
    print(df_throughput)
    print(f"\nThroughput moyen : {avg:.1f} tickets/semaine")
    plot_throughput(cols, avg, df_throughput)