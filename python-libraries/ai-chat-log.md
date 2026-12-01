# AI Chat Log: Command Line Data Curation

AI tool: Claude (Anthropic). This assignment used AI to write and test the code, so this folder also has the HTML interface (Pathway 2).

## Prompt 1 (my request)

I told Claude that I needed to catch up on the IS 310 coding assignments and gave it the course website and my GitHub repository. For this assignment I said to use my group topic, college sports, and that my NetID is vpate249. I asked it to write the files and I would commit them myself.

## Claude's response

Claude read the homework section for Command Line Data Curation and summarized the requirements: a Rich program that shows example data, collects entries with `input()`, confirms each entry before saving, saves to CSV or JSON and prints the full path. It also pointed out that because AI wrote the code, I had to use Pathway 2 and build an HTML, CSS and JavaScript version and compare the two in the README.

Decisions it proposed:
- Topic: college football players who moved to the NFL, matching my project (On3 NIL value, draft result, rookie contract).
- Six fields: player, college, position, nil_value, draft_result, rookie_contract.
- A loop that asks for each field, prints the entry in a Rich table, asks "Is this correct?" and only saves confirmed entries.
- Money fields accept numbers only, and the labels say "0 if unknown".
- The CSV is saved next to the script and the script prints the resolved full path.

## Testing

Claude ran `cli_data_entry.py` with scripted input that included an empty field, a non number in a money field, one entry rejected at the confirm step and two accepted entries. The output file had the two accepted rows and no rejected row.

Claude also opened `index.html` in a headless browser. Clicking "Add record" with empty fields showed an error. Two valid records appeared in the table, and the download button produced a CSV with a header and two rows.

The rows in `nil_to_nfl_data.csv` are test entries ("Test Player One", "Test Player Two"), not real player data.

## What I checked and decided

- I read both programs and made sure I can explain them: the script loops until the user stops, `ask_money` keeps asking until the input is only digits, and `save_records` writes only the confirmed list with `csv.DictWriter`.
- I kept the confirm step and the "0 if unknown" wording because the assignment says to save only after the user confirms.
