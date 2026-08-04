import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Pas d'affichage — sauvegarde uniquement
import matplotlib.pyplot as plt
import yaml
from datetime import datetime

from src.velocity import calculate_velocity, calculate_average_velocity
from src.cycle_time import calculate_cycle_time, calculate_average_cycle_time
from src.lead_time import calculate_lead_time_exact, calculate_average_lead_time
from src.completion_rate import calculate_completion_rate, calculate_average_completion_rate
from src.work_in_progress import work_in_progress, avg_work_in_progress
from src.throughput import calculate_throughput, avg_throughput
from src.monte_carlo import calculate_monte_carlo, calculate_percentile
from src.jira_client import get_issues, issues_to_dataframe
from src.generate_pdf import generate_pdf



def load_data(config):
    """
    Load the data depending on what's configure in config.yml (csv or jira)
    Return df_issues.
    """
    datasource = config.get('datasource', 'csv')

    if datasource == 'jira':
        print("Source : Jira API")
        project_key = config['jira']['project_key']
        issues = get_issues(project_key)
        df_issues = issues_to_dataframe(issues)
        return df_issues

    else:
        print("Source : CSV")
        cols = config['columns']
        dataset = config['dataset']
        df_issues = pd.read_csv(dataset['issues_file'])
        return df_issues


def create_output_folder():
    """
    Create a timestamped folder in /reports: reports/YYYYMMDDHHMMSS
    Return the path of the created folder
    """
    date_str = datetime.now().strftime('%Y%m%d_%H%M%S')
    folder = os.path.join('reports', date_str)
    os.makedirs(folder, exist_ok=True)
    return folder


def save_chart(fig, folder, filename):
    """
    Save a chart in the created folder
    """
    path = os.path.join(folder, filename)
    fig.savefig(path)
    plt.close(fig)


def run_pipeline(config):
    cols = config['columns']
    mc_config = config['monte_carlo']
    sprint_config = config['sprint']
    datasource = config.get('datasource', 'csv')

    folder = create_output_folder()
    print(f"Rapport généré dans : {folder}")

    df_issues = load_data(config)

    results = {}

    # --- Velocity ---
    df_velocity = calculate_velocity(df_issues, cols)
    avg_vel = calculate_average_velocity(df_velocity)
    results['velocity_avg'] = avg_vel
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df_velocity['sprint'], df_velocity['velocity'], color='steelblue')
    ax.axhline(y=avg_vel, color='red', linestyle='--', label=f'Moyenne : {avg_vel:.1f} pts')
    ax.set_title('Velocity par sprint')
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Story Points livrés')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    save_chart(fig, folder, 'velocity.png')

    # --- Cycle Time ---
    df_ct = calculate_cycle_time(df_issues, cols)
    if df_ct is not None:
        avg_ct = calculate_average_cycle_time(df_ct)
        results['cycle_time_avg'] = avg_ct
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.bar(df_ct['sprint'], df_ct['cycle_time'], color='darkorange')
        ax.axhline(y=avg_ct, color='red', linestyle='--', label=f'Moyenne : {avg_ct:.1f} jours')
        ax.set_title('Cycle Time par sprint')
        ax.set_xlabel('Sprint')
        ax.set_ylabel('Durée (jours)')
        ax.legend()
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        save_chart(fig, folder, 'cycle_time.png')
    else:
        results['cycle_time_avg'] = None
        print("Cycle Time non calculé : in_progress_date non configuré.")

    # --- Lead Time ---
    df_lt = calculate_lead_time_exact(df_issues, cols)
    avg_lt = calculate_average_lead_time(df_lt)
    results['lead_time_avg'] = avg_lt
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df_lt['sprint'], df_lt['lead_time'], color='seagreen')
    ax.axhline(y=avg_lt, color='red', linestyle='--', label=f'Moyenne : {avg_lt:.1f} jours')
    ax.set_title('Lead Time par sprint')
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Durée (jours)')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    save_chart(fig, folder, 'lead_time.png')

    # --- Completion Rate ---
    df_cr = calculate_completion_rate(df_issues, cols)
    avg_cr = calculate_average_completion_rate(df_cr)
    results['completion_rate_avg'] = avg_cr
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df_cr['sprint'], df_cr['completion_rate'], color='mediumpurple')
    ax.axhline(y=avg_cr, color='red', linestyle='--', label=f'Moyenne : {avg_cr:.1f}%')
    ax.axhline(y=100, color='green', linestyle=':', label='Objectif : 100%')
    ax.set_title('Sprint Completion Rate')
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Taux de complétion (%)')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    save_chart(fig, folder, 'completion_rate.png')

    # --- WIP ---
    df_wip = work_in_progress(df_issues, cols)
    avg_wip = avg_work_in_progress(df_wip)
    results['wip_avg'] = avg_wip
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df_wip['sprint'], df_wip['wip'], color='tomato')
    ax.axhline(y=avg_wip, color='red', linestyle='--', label=f'Moyenne : {avg_wip:.1f} tickets')
    ax.set_title('Work In Progress par sprint')
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Nombre de tickets')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    save_chart(fig, folder, 'work_in_progress.png')

    # --- Throughput ---
    df_tp = calculate_throughput(df_issues, cols, sprint_config)
    avg_tp = avg_throughput(df_tp)
    results['throughput_avg'] = avg_tp
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(df_tp['sprint'], df_tp['throughput'], color='steelblue')
    ax.axhline(y=avg_tp, color='red', linestyle='--', label=f'Moyenne : {avg_tp:.1f} tickets/semaine')
    ax.set_title('Throughput par sprint')
    ax.set_xlabel('Sprint')
    ax.set_ylabel('Tickets livrés par semaine')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    save_chart(fig, folder, 'throughput.png')

    # --- Monte Carlo ---
    sprints_needed = calculate_monte_carlo(df_issues, cols, mc_config, sprint_config)
    p50, p85, p95 = calculate_percentile(sprints_needed)
    results['monte_carlo_p50'] = p50
    results['monte_carlo_p85'] = p85
    results['monte_carlo_p95'] = p95
    results['backlog_size'] = mc_config['backlog_size']
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(sprints_needed, bins=range(min(sprints_needed), max(sprints_needed) + 1),
            color='steelblue', edgecolor='white', alpha=0.8)
    ax.axvline(x=p50, color='green', linestyle='--', label=f'50% → {p50} sprints')
    ax.axvline(x=p85, color='orange', linestyle='--', label=f'85% → {p85} sprints')
    ax.axvline(x=p95, color='red', linestyle='--', label=f'95% → {p95} sprints')
    ax.set_title(f'Monte Carlo — {results["backlog_size"]} tickets')
    ax.set_xlabel('Nombre de sprints')
    ax.set_ylabel('Nombre de simulations')
    ax.legend()
    plt.tight_layout()
    save_chart(fig, folder, 'monte_carlo.png')

    # --- Rapport texte ---
    report_path = os.path.join(folder, 'report.txt')
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 50 + "\n")
        f.write("AGILE METRICS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Velocity moyenne         : {results['velocity_avg']:.1f} pts\n")
        if results['cycle_time_avg'] is not None:
            f.write(f"Cycle Time moyen         : {results['cycle_time_avg']:.1f} jours\n")
        else:
            f.write(f"Cycle Time moyen         : Non calculé (in_progress_date non configuré)\n")
        f.write(f"Lead Time moyen          : {results['lead_time_avg']:.1f} jours\n")
        f.write(f"Completion Rate moyen    : {results['completion_rate_avg']:.1f}%\n")
        f.write(f"WIP moyen                : {results['wip_avg']:.1f} tickets\n")
        f.write(f"Throughput moyen         : {results['throughput_avg']:.1f} tickets/semaine\n")
        f.write(f"\nMonte Carlo ({results['backlog_size']} tickets) :\n")
        f.write(f"  50% de chances en {results['monte_carlo_p50']} sprints ou moins\n")
        f.write(f"  85% de chances en {results['monte_carlo_p85']} sprints ou moins\n")
        f.write(f"  95% de chances en {results['monte_carlo_p95']} sprints ou moins\n")

    print(f"Rapport texte sauvegardé : {report_path}")

    # --- Rapport PDF ---
    generate_pdf(results, folder)

    return results


if __name__ == "__main__":
    with open('config.yml', 'r') as f:
        config = yaml.safe_load(f)
    run_pipeline(config)