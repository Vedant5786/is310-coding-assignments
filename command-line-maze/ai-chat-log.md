# AI Chat Log: Lost & Found in the Cultural Command Line

AI tool: Claude (Anthropic).

## Prompt 1 (my request)

I asked Claude to catch me up on the IS 310 coding assignments and told it my topic should be my group's college sports project. I asked it to write the files so I could commit them.

## Claude's response

Claude read the homework section and listed what the maze needed: a theme, an entrance and a solution, at least 5 directories, at least 5 files, one hidden file or directory, clues, a README with the maze name and my name, a `hide-dotfiles.ps1` for Windows, and a zip that does not include the README.

It proposed a maze called "The Money Trail" about money in college sports:
- Entrance file: `start_here.txt`
- Correct path: `tv-deals` then a hidden note in `locker-room` (`.player-note.txt`) then a hidden `.vault` folder in `nil-collective` then `nfl-draft-night/combine/draft-board.txt` then `exit-gate/the-answer.txt`
- Dead ends: `ticket-office`, `booster-club`, `scoreboard`
- 15 directories and 18 files in total, with three hidden items on the path or near it
- The final file holds a secret phrase that ties back to my project question: a valuation is not earnings.

## Testing

Claude built the folder, zipped it without the README and unzipped a fresh copy to walk the correct path from the first file to the last one. Every clue led to the next one and the hidden items showed up with `ls -a`. The PowerShell script is the one provided in the lesson.

## What I checked

I read the clues to make sure the facts in them (media rights bring in a large share of money, NIL valuations are estimates and not paychecks) match what I use in my project.
