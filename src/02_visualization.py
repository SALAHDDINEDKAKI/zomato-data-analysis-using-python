import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.container import BarContainer
from configs import CLEANED_DATA_PATH, IMAGES_DIR

# GitHub dark colors
BG = '#0d1117'    # background
TEXT = '#e6edf3'  # titles and labels
GRID = '#30363d'  # grid and borders
BAR = '#58a6ff'   # single-color charts

sns.set_theme(style='darkgrid', rc={
    'figure.facecolor': BG,
    'axes.facecolor': BG,
    'axes.edgecolor': GRID,
    'grid.color': GRID,
    'text.color': TEXT,
    'axes.labelcolor': TEXT,
    'xtick.color': TEXT,
    'ytick.color': TEXT,
})


# ---------- helpers: code that every chart shares ----------
def add_bar_labels(ax):
    """Write the number on top of every bar."""
    for container in ax.containers:
        if isinstance(container, BarContainer):
            ax.bar_label(container, padding=3)


def save_plot(ax, title, xlabel, ylabel, filename):
    """Add the titles, save the chart and close it."""
    ax.set_title(title, fontsize=16, fontweight='bold')
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / filename, dpi=150)
    plt.close()
    print(f'Saved: {filename}')


# ---------- charts: one function per question ----------
# What kind of restaurants make up our platform?
def plot_restaurant_type(df):
    plt.figure(figsize=(10, 6))
    order = df['listed_in_type'].value_counts().index
    ax = sns.countplot(data=df, x='listed_in_type', hue='listed_in_type', order=order)
    add_bar_labels(ax)
    save_plot(ax, 'Restaurants by Type', 'Restaurant Type', 'Count',
              'restaurant_type_count.png')


# How many partners accept online orders and table bookings?
def plot_online_order_and_table_booking(df):
    plt.figure(figsize=(10, 6))
    ax = sns.countplot(data=df, x='online_order', hue='book_table', palette='Set1')
    add_bar_labels(ax)
    ax.legend(title='Table Booking')
    save_plot(ax, 'Online Ordering and Table Booking', 'Online Ordering', 'Count',
              'online_order_and_table_booking.png')


# What does a typical rating look like?
def plot_rating_distribution(df):
    plt.figure(figsize=(10, 6))
    ax = sns.histplot(data=df, x='rate', bins=20, kde=True, color=BAR)
    save_plot(ax, 'Distribution of Restaurant Ratings', 'Rating', 'Count',
              'rating_distribution.png')


# Do restaurants with online ordering get better ratings?
def plot_online_order_vs_rating(df):
    plt.figure(figsize=(8, 6))
    ax = sns.boxplot(data=df, x='online_order', y='rate',
                     hue='online_order', palette='Set2', legend=False)
    save_plot(ax, 'Ratings by Online Ordering', 'Online Ordering', 'Rating',
              'online_order_vs_rating.png')


# Which types rely most on online ordering?
def plot_online_order_by_type(df):
    table = pd.crosstab(df['listed_in_type'], df['online_order'],
                        normalize='index') * 100
    plt.figure(figsize=(8, 6))
    ax = sns.heatmap(table, annot=True, fmt='.0f', cmap='Blues',
                     cbar_kws={'label': '% of restaurants'})
    save_plot(ax, 'Online Ordering by Type (%)', 'Online Ordering', 'Restaurant Type',
              'online_ordering_by_type.png')


# ---------- run ----------
def main():
    df = pd.read_csv(CLEANED_DATA_PATH)
    IMAGES_DIR.mkdir(exist_ok=True)

    plot_restaurant_type(df)
    plot_online_order_and_table_booking(df)
    plot_rating_distribution(df)
    plot_online_order_vs_rating(df)
    plot_online_order_by_type(df)


if __name__ == '__main__':
    main()