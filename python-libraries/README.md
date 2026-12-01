# Command Line Data Curation

This folder has two ways to enter the same data: a Python command line app and a plain HTML page.

## What the data is about

The data is about college football players who moved to the NFL. This matches my group project, where I want to compare a player's On3 NIL valuation in college with his draft result and his rookie contract. Each record has six fields:

| Field | Meaning |
|---|---|
| player | Player name |
| college | College the player came from |
| position | Position, like QB or WR |
| nil_value | On3 NIL valuation in US dollars (0 if unknown) |
| draft_result | Round and pick, or Undrafted |
| rookie_contract | Total rookie contract value in US dollars (0 if unknown) |

## Files

- `cli_data_entry.py`: the command line app (uses Rich)
- `index.html`, `style.css`, `script.js`: the HTML version
- `requirements.txt`: packages to install
- `nil_to_nfl_data.csv`: sample file the script saved. The two rows in it are test entries I typed to check the script ("Test Player One" and "Test Player Two"). They are not real players.
- `rich_example.py`: the practice file from the lesson
- `ai-chat-log.md`: record of the AI help I used

## How to run the command line app

1. Make a virtual environment and turn it on.
   - Windows PowerShell: `python -m venv .venv` then `.venv\Scripts\Activate.ps1`
   - macOS or Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
2. Install the requirements: `python -m pip install -r requirements.txt`
3. Run it: `python cli_data_entry.py`

The app shows a table of two example rows first. Then it asks for each field. After each player it prints the entry back in a table and asks if it is correct. If the answer is not `y`, the entry is thrown away and you enter it again. Only confirmed entries are saved. When you are done, it saves a CSV next to the script and prints the full file path.

## How to use the HTML version

Open `index.html` in a browser. There is no server or database. Fill in the fields, click "Add record", and add at least two records. Empty fields and non number dollar amounts are rejected with a message. The records show in a table on the page, and the "Download CSV" button saves them as `nil_to_nfl_data_web.csv`.

## AI pathway

I used AI to write and test the code, so I followed Pathway 2 and built the HTML version too. The full record is in `ai-chat-log.md`.

## Comparing the two interfaces

**What each one makes easier or harder.** The command line app makes it easy to force a careful order. You have to answer every question one at a time and confirm the entry before it is saved, so it is hard to skip a field by accident. But it is slow for entering many players, and a typo means you have to type the whole entry again. The HTML page is faster for several records because all fields are in front of you and the table shows everything you have entered. The downside is that the records only live in the open page. If you close the tab before downloading the CSV, they are gone.

**Different choices.** In the command line version the confirm step is a question after each player. In the HTML version there is no confirm step. Instead, the person can see the record in the table right away. I kept the same six fields in both, but the HTML version uses number inputs for the dollar fields, so the browser already blocks letters before my own check runs. The command line version has to reject bad input itself. Both versions refuse empty fields. I also wrote "0 if unknown" in the labels for the money fields, because an NIL value is an estimate and sometimes there is no value at all, and I did not want a blank to be confused with a real zero without saying so.

**What the AI contributed and what I changed.** Claude wrote the first version of both programs and ran them with test input. The topic and the six fields come from my own project plan in the group repository. Claude suggested the "0 if unknown" wording and the confirm loop, and I kept both.

**Which one fits better.** For my project I think the HTML version fits better for a small team, because teammates can fill it in without installing Python. The command line version fits better for data cleaning later, since it is a script I can extend, for example by checking a draft result against a list of valid rounds. I would also say neither interface solves the real problem in my topic. An NIL valuation is an estimate from one company, and a form that only has a number box can hide how uncertain that number is.
