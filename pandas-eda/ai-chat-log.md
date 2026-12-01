# AI Chat Log: Exploring and Visualizing Culture

AI tool: Claude (Anthropic).

## My request

I asked Claude to catch me up on all of my IS 310 assignments and write the files for me to commit.

## Claude's response

Claude read the homework: a Jupyter notebook in `pandas-eda` with one Responsible Datasets in Context dataset, an exploration of its shape and contents, at least one Altair chart with tooltips, a Markdown explanation, and a README. It listed the datasets on the site and picked the Top 500 Novels dataset, because it has a CSV in the project's GitHub repository and many columns to explore. None of the datasets are about sports.

It downloaded the CSV and found three things that shaped the notebook:
- `gr_num_ratings` and `gr_num_reviews` are text with commas (like `269,435`), so they need cleaning before charting.
- `author_gender` only has `male` (355) and `female` (145).
- `pg_orig_url` is empty for 436 rows and `author_field_of_activity` for 171.

It built the notebook with: load and inspect, who is on the list, cleaning, a chart of novels by decade and author gender, a scatter plot of library holdings against Goodreads ratings, and a bar chart of the most rated novels. It ran all of the cells, then checked the numbers in the Markdown text against the data. It fixed one sentence where the first draft said the gender column had an "unknown" value, which it does not, and replaced a vague claim about decades with the counts it measured (about 90 percent published after 1850, 74 novels in the 2000s).

## What I checked

I ran the notebook myself, read each cell so I can explain it, and looked at the chart tooltips.
