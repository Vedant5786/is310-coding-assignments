# AI Chat Log: Init IS310

AI tool: Claude (Anthropic). I used it to set up my repo, fix terminal errors and put together my README. Below are my prompts and what Claude answered, in order. I left out small replies like "done" and "ok".

## 1. Starting the assignment

**Me:** "IS 357 HW help", then I pasted the full text of the Init IS310 homework and said I would tell it how far along I was.

**Claude:** It said the homework needed a GitHub repo, a README with proof of installation for Slack, Hypothesis, GitHub, Python, Git and VS Code, an `ai-chat-log.md`, and screenshots in an `images` folder. It asked where I was in the process.

## 2. Creating the repo

**Me:** "I downloaded github desktop version and created the repo". Later I said I had accidentally made a repo online and could not publish the one from my computer because the name already existed.

**Claude:** It told me to delete the empty online repo (it had no files I needed) and publish again from GitHub Desktop. After I did that, it told me to create `README.md`, `ai-chat-log.md` and an `images` folder in the local repo.

## 3. Installing and configuring tools

**Me:** "I just downloaded VS code, give me all the code I can paste in terminal to download everything". It asked which operating system and I said Windows.

**Claude:** It gave me commands to check Python and Git, install them with `winget`, and set `git config --global user.name` and `user.email`. It said the user name has to be my exact GitHub username and the email has to be the one on my GitHub account.

**Me:** I pasted a red error after the git config command.

**Claude:** It explained that the terminal was stuck at a `>>` prompt because the quotes I pasted were curly quotes. It told me to press Ctrl+C and run the commands again without quotes.

**Me:** I pasted "git : The term 'git' is not recognized...", then the `winget` output that said no upgrade was available.

**Claude:** It said Git was already installed, so the problem was that VS Code had opened before Git was on the PATH. It told me to close VS Code completely and open it again, then run `git --version`. That worked (git version 2.55.0.windows.5), and `python --version` gave Python 3.12.10.

## 4. Writing the README

**Me:** "can you give me the updated readme file which i can directly upload here so this way I dont need to do anything. ask me for whatever info or ss is needed"

**Claude:** It wrote a README with my GitHub username, Python and Git versions and an AI Tool/Workflow section, and asked me to confirm that I had joined Slack and the Hypothesis group. I said Slack was done and I was not sure about Hypothesis.

**Me:** I uploaded screenshots of the Slack channel and the Hypothesis group.

**Claude:** It confirmed both were valid proof and told me what to name the files: `slack-installation.png` and `hypothesis-installation.png`.

## 5. Fixing problems before committing

**Me:** I uploaded a GitHub Desktop screenshot showing five changed files.

**Claude:** It noticed my image files had double `.png.png` extensions, that my username in the README was still a placeholder, and that I did not have a VS Code screenshot yet.

**Me:** I uploaded a screenshot of the README on GitHub where every image was broken.

**Claude:** It found the folder was named `image` and the README linked to `images`. I renamed the folder and the images loaded.

**Me:** "how do i get proof for vs code"

**Claude:** It told me to use the Windows Snipping Tool to screenshot VS Code with the project open and save it as `vscode-installation.png` in the images folder.

## 6. The AI chat log

**Me:** "i done have the AI chatlog one, make onbe thats ready for me to upload"

**Claude:** It wrote a first version of this file. This version replaces it with fuller prompts and responses, because the course says the log should be more than a summary.

## What I took from it

- Git needs to be on the PATH before VS Code starts, which is why restarting fixed my error.
- GitHub image links depend on exact folder and file names, and a single wrong letter breaks all of them.
- Pasted text from a chat can carry curly quotes that a terminal will not accept.
