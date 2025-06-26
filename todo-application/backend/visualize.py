import re
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from io import StringIO

def parse_benchmark_output(output):
    """Parse your bash script output into a DataFrame"""
    pattern = r"Framework: (\w+).*?Total time: ([\d.]+) seconds.*?Throughput: ([\d.]+) req/s"
    matches = re.findall(pattern, output, re.DOTALL)
    
    df = pd.DataFrame(matches, columns=['Framework', 'Total Time', 'Throughput'])
    df['Total Time'] = df['Total Time'].astype(float)
    df['Throughput'] = df['Throughput'].astype(float)
    return df

def create_visualizations(df):
    """Create multiple visualization types"""
    sns.set_theme(style="whitegrid")
    
    # Visualization 1: Bar chart (Throughput)
    plt.figure(figsize=(10, 6))
    bar1 = sns.barplot(x='Framework', y='Throughput', data=df, palette='viridis')
    bar1.set_title('Framework Throughput Comparison (req/s)')
    bar1.bar_label(bar1.containers[0])
    plt.savefig('throughput_bar.png')
    plt.close()
    
    # Visualization 2: Horizontal bar chart (Total Time)
    plt.figure(figsize=(10, 6))
    bar2 = sns.barplot(x='Total Time', y='Framework', data=df, palette='rocket')
    bar2.set_title('Total Request Processing Time Comparison (seconds)')
    bar2.bar_label(bar2.containers[0])
    plt.savefig('total_time_bar.png')
    plt.close()
    
    # Visualization 3: Pie chart (Throughput distribution)
    plt.figure(figsize=(8, 8))
    plt.pie(df['Throughput'], labels=df['Framework'], autopct='%1.1f%%', 
            colors=sns.color_palette('pastel'), startangle=90)
    plt.title('Throughput Distribution Among Frameworks')
    plt.savefig('throughput_pie.png')
    plt.close()
    
    # Visualization 4: Radar chart (Comparison)
    categories = ['Throughput', 'Total Time']
    N = len(categories)
    
    angles = [n / float(N) * 2 * 3.14159 for n in range(N)]
    angles += angles[:1]
    
    plt.figure(figsize=(8, 8))
    ax = plt.subplot(111, polar=True)
    ax.set_theta_offset(3.14159 / 2)
    ax.set_theta_direction(-1)
    
    for idx, row in df.iterrows():
        values = row[['Throughput', 'Total Time']].values.flatten().tolist()
        values += values[:1]
        ax.plot(angles, values, linewidth=1, linestyle='solid', 
                label=row['Framework'])
        ax.fill(angles, values, alpha=0.1)
    
    plt.xticks(angles[:-1], categories)
    ax.set_rlabel_position(0)
    plt.title("Framework Performance Radar Chart", size=15, y=1.1)
    plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
    plt.savefig('radar_chart.png', bbox_inches='tight')
    plt.close()
    
    # Visualization 5: Side-by-side comparison
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    sns.barplot(x='Framework', y='Throughput', data=df, palette='viridis')
    plt.title('Throughput (req/s)')
    
    plt.subplot(1, 2, 2)
    sns.barplot(x='Framework', y='Total Time', data=df, palette='viridis')
    plt.title('Total Time (seconds)')
    
    plt.tight_layout()
    plt.savefig('side_by_side.png')
    plt.close()

if __name__ == "__main__":
    # Read output from benchmark.sh (pipe it to this script)
    import sys
    output = sys.stdin.read()
    
    df = parse_benchmark_output(output)
    print("\nParsed Data:")
    print(df.to_markdown(index=False))
    
    create_visualizations(df)
    print("\nGenerated 5 visualizations:")
    print("- throughput_bar.png")
    print("- total_time_bar.png")
    print("- throughput_pie.png")
    print("- radar_chart.png")
    print("- side_by_side.png")