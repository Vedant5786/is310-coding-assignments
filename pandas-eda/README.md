# Exploring and Visualizing Culture: Top 500 Novels

## What this is

`novels_eda.ipynb` is a Jupyter notebook that explores the dataset *Library Checkouts and Metadata for the Top 500 "Greatest" Novels* from [Responsible Datasets in Context](https://www.responsible-datasets-in-context.com/posts/top-500-novels/top-500-novels.html). The data is a list of the 500 novels most widely held in libraries according to OCLC, with author details and Goodreads ratings added.

The notebook loads the CSV with Pandas, looks at its shape and missing values, checks who is on the list, cleans the Goodreads counts, and makes three Altair charts with tooltips. Markdown cells explain what I noticed.

## Files

- `novels_eda.ipynb`: the notebook (saved with its outputs, so the charts show on GitHub)
- `top-500-novels-metadata_2025-01-11.csv`: the dataset file from the project's GitHub repository
- `ai-chat-log.md`: record of the AI help I used

## How to run it

```
python -m venv .venv
.venv\Scripts\Activate.ps1      (Windows PowerShell)
python -m pip install pandas "altair[all]" jupyter
jupyter notebook
```

On macOS or Linux, use `source .venv/bin/activate`. Open `novels_eda.ipynb` and choose the virtual environment as the kernel. Then run all cells. The notebook reads the CSV in the same folder. The Altair charts are interactive, so hover over the points and bars to see the tooltips.

## Dataset note

The dataset page lists some limits that matter for this notebook. Author gender is a binary label from VIAF, nationality is only the first one listed, and the sources are mostly English language, so the list leans toward U.S. and U.K. authors.
