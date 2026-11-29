
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.figure(figsize=(12, 6))

    plt.scatter(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # Create first line of best fit
    result1 = linregress(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    years1 = pd.Series(range(1880, 2051))

    sea_levels1 = (
        result1.slope * years1 + result1.intercept
    )

    plt.plot(
        years1,
        sea_levels1,
        color='red',
        label='Best fit from 1880'
    )

    # Create second line of best fit
    df_recent = df[df['Year'] >= 2000]

    result2 = linregress(
        df_recent['Year'],
        df_recent['CSIRO Adjusted Sea Level']
    )

    years2 = pd.Series(range(2000, 2051))

    sea_levels2 = (
        result2.slope * years2 + result2.intercept
    )

    plt.plot(
        years2,
        sea_levels2,
        color='green',
        label='Best fit from 2000'
    )

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
