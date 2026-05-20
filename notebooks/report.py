import marimo

__generated_by_class = "Marimo"
app = marimo.App()

@app.cell
def __():
	import matplotlib.pyplot as plt
	import pandas as pd
	return plt, pd 


@app.cell
def __(pd):
	df = pd.read_csv("data/features/events.csv")
	return df 


@app.cell
def __(df, plt):
	plt.hist(df["duration_minutes"])
	plt.title("Distribution of Event Durations (minutes)")
	plt.xlabel("Duration Minutes")
	plt.ylabel("Count")
	plt.gca()
	return

if __name__ == "__main__":
	app.run()
