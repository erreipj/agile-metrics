import pandas as pd
import matplotlib.pyplot as plt
import yaml


def load_config(config_path='config.yml'):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def calculate_velocity(df_issues, cols):
    """
    Calcule la velocity par sprint.
    Velocity = somme des story points des tickets Done par sprint.
    Retourne un DataFrame avec sprint et velocity.
    """
    df_done = df_issues[df_issues[cols['status']] == cols['status_done_value']]
    velocity = df_done.groupby(cols['sprint'])[cols['story_points']].sum().reset_index()
    velocity.columns = ['sprint', 'velocity']
    return velocity


def calculate_average_velocity(velocity_df):
    """
    Calcule la velocity moyenne.
    """
    return velocity_df['velocity'].mean()


def plot_velocity(velocity_df, avg_velocity):
    """
    Génère et sauvegarde le graphique de velocity.
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(velocity_df['sprint'], velocity_df['velocity'], color='steelblue')
    ax.axhline(y=avg_velocity, color='red', linestyle='--', label=f'Moyenne : {avg_velocity:.1f} pts')
    ax.set_title('Velocity par sprint', fontsize=14)
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Story Points livrés')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('charts/velocity.png')
    plt.show()
    print("\nGraphique sauvegardé dans charts/velocity.png")


if __name__ == "__main__":
    config = load_config()
    cols = config['columns']
    dataset = config['dataset']

    df_issues = pd.read_csv(dataset['issues_file'])

    velocity = calculate_velocity(df_issues, cols)
    avg_velocity = calculate_average_velocity(velocity)

    print("=== VELOCITY PAR SPRINT ===")
    print(velocity)
    print(f"\nVelocity moyenne : {avg_velocity:.1f} points")

    plot_velocity(velocity, avg_velocity)