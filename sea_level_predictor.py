import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Import data
df = pd.read_csv("epa-sea-level.csv")

def draw_plot():
    fig, ax = plt.subplots(figsize=(12,6))
    
    # Scatter plot
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # First Line of Best Fit (All Data)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = pd.Series(range(df['Year'].min(), 2051))
    sea_level_all = res_all.slope * years_all + res_all.intercept
    plt.plot(years_all, sea_level_all, label='Fit: All Data', color='red')
    
    # Second Line of Best Fit (Since 2000)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    sea_level_recent = res_recent.slope * years_recent + res_recent.intercept
    plt.plot(years_recent, sea_level_recent, label='Fit: Since 2000', color='green')
    
    # Labels, title, legend
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    plt.legend()
    
    fig.savefig('sea_level_plot.png')
    return fig
