import matplotlib.pyplot as plt

line = list() #contains a single line
singleElement = list()
tasks = dict() #contains all the tasks
number = -1
fhand = open('cpm.txt') #TWO FILES: cpm.txt and cpm1.txt
# =============================================================================
# PLOTTING AND PDF EXPORT
# =============================================================================
try:
    # Create a list of tasks sorted by their ES (Early Start) time
    sorted_tasks = sorted(tasks.values(), key=lambda t: int(t['ES']))

    # Prepare data for plotting
    names = [task['name'] for task in sorted_tasks]
    start_times = [int(task['ES']) for task in sorted_tasks]
    durations = [int(task['duration']) for task in sorted_tasks]
    float_times = [int(task['float']) for task in sorted_tasks]

    # Identify the critical path
    is_critical = [task['isCritical'] for task in sorted_tasks]
    critical_durations = [d if c else 0 for d, c in zip(durations, is_critical)]
    non_critical_durations = [d if not c else 0 for d, c in zip(durations, is_critical)]

    # Calculate the start for the float time bars
    float_starts = [start_times[i] + durations[i] - 1 for i in range(len(sorted_tasks))]

    # Set up the plot
    fig, ax = plt.subplots(figsize=(12, 8))

    # Plot the critical tasks first
    ax.barh(names, critical_durations, left=start_times, color='red', label='Critical Path')

    # Plot the non-critical tasks
    ax.barh(names, non_critical_durations, left=start_times, color='green', label='Non-Critical Tasks')

    # Plot the float/slack time for non-critical tasks
    ax.barh(names, float_times, left=float_starts, color='lightgray', label='Float Time (Slack)', alpha=0.6)

    # Add text labels for each task bar
    for i, task in enumerate(sorted_tasks):
        # Task Name and Duration
        ax.text(start_times[i] - 0.5, i, f"Task {task['id']}\n({task['duration']})", va='center', ha='right', fontsize=9)
        # ES, EF, LS, LF values
        ax.text(start_times[i], i + 0.2, f"ES: {task['ES']}\nEF: {task['EF']}", va='center', ha='left', fontsize=8, color='black')
        ax.text(float_starts[i] + float_times[i], i + 0.2, f"LS: {task['LS']}\nLF: {task['LF']}", va='center', ha='right', fontsize=8, color='black')

    # Customize the plot
    ax.set_xlabel('Time (Days)')
    ax.set_title('CPM Gantt Chart')
    ax.invert_yaxis()  # Put the first task at the top
    ax.grid(axis='x', linestyle='--', alpha=0.7)
    ax.legend()

    # Save the plot to a PDF file
    pdf_file = "cpm_results.pdf"
    plt.savefig(pdf_file)
    print(f"\n✅ Plot saved successfully to {pdf_file}")

except Exception as e:
    print(f"An error occurred while plotting: {e}")