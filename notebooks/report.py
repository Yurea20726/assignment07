import marimo

__generated_with = "0.23.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import matplotlib.pyplot as plt

    df = pd.read_csv("data/features/events.csv")

    plt.hist(df["duration_minutes"])
    plt.xlabel("Duration Minutes")
    plt.ylabel("Count")
    plt.title("Distribution of Event Durations")

    plt.gca()
    return


if __name__ == "__main__":
    app.run()
