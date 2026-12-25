# GitHub - farilyaz/ahenobarbus: Does your Mac freeze when many AI agents run in parallel? aheno is a macOS CLI and load balancer for Claude Code, Codex and other coding agents. Heavy builds and tests take turns, and slow down or pause under memory pressure, high CPU or overheating. · GitHub

- Source URL: https://github.com/farilyaz/ahenobarbus
- Final URL: https://github.com/farilyaz/ahenobarbus
- Fetched: 2026-12-25 (IST)
- Rendered screenshot: [media/github-farilyaz-ahenobarbus-hero.jpg](media/github-farilyaz-ahenobarbus-hero.jpg)

---

Skip to content
Navigation Menu
Products
Developers
Businesses
Resources
Pricing
Search
/
Sign in
Sign up
farilyaz
ahenobarbus
Repository navigation
Code
Issues
10
 (10)
Pull requests
Actions
Security and quality
Insights
ahenobarbus
Public
Notifications
Fork0
 (0)
Star15
 (15)
main
1 Branch
8 Tags
Code
Latest commit
farilyaz
The installer no longer restarts the guard by force
eb83c19
 · 
History
88 Commits
Folders and files
Name	Last commit message	Last commit date

.claude-plugin
	
Version 0.4.1
	

.github
	
Tests: get fish ready-made
	

assets
	
A cleaner picture in the README
	

docs
	
Keep slowed jobs slowed during an update, explain the squares, comple…
	

plugin
	
Say it in plain words in the directory plugin
	

scripts
	
Keep slowed jobs slowed during an update, explain the squares, comple…
	

skills/mac-freezing
	
A plugin for Anthropic's directory that installs nothing
	

src
	
The last big job rests properly after it made room
	

tests
	
The installer no longer restarts the guard by force
	

.gitignore
	
Version 0.2.0: cooler, smaller, and installs with one command
	

CHANGELOG.md
	
The installer no longer restarts the guard by force
	

Cargo.lock
	
Version 0.4.1
	

Cargo.toml
	
Version 0.4.1
	

LICENSE
	
Ahenobarbus 0.1.0
	

README.md
	
aheno log --share: how it went, without names
	

install.sh
	
The installer no longer restarts the guard by force
	

rustfmt.toml
	
Ahenobarbus 0.1.0
	
Repository files navigation
README
MIT license
ahenobarbus

A load balancer for AI agents on your Mac.

Does your Mac lag, freeze or overheat with several Claude Code or Codex agents? This command-line tool puts what you are using first.

aheno.xyz · Now in the Claude plugin directory

 

Every agent starts its own builds, tests and scripts, and none of them knows about the others. ahenobarbus is a free macOS CLI that makes them share. The command is aheno:

You first. When your Mac struggles while you use it, agents' jobs make room on the fast cores for your browser and apps. They get full speed back when there is room, or when you leave.
Fair shares. When several agents fill the Mac while you use it, it aims to keep 20% of the CPU free and divides the rest. The greedy one gives way, not the small one.
Wait. Heavy commands stand in line until there is room.
Ease. Long loads move to the cooler cores, one job at a time, before your Mac gets hot.
Pause. If memory runs out, or macOS keeps moving it to the disk, the newest agent jobs pause, and your own builds only after them. They continue where they stopped.

Nothing is ever killed.

Install
curl -fsSL https://github.com/farilyaz/ahenobarbus/releases/latest/download/install.sh | sh

That is one 0.3 MB download, about a second, and one question. Then close the terminal and forget about it: it works in the background, starts at login, and takes less than 1% of one core. Or use Homebrew, then run aheno setup:

brew install farilyaz/tap/aheno
Or let your agent do it

Tell it:

My Mac freezes when my agents work. Install github.com/farilyaz/ahenobarbus and set it up.

It installs aheno and runs aheno setup. Your Mac then asks you for one click, and it watches from then on, also when no agent is looking. In Claude Code you can add the skill for this, so it knows what to do when your Mac struggles:

/plugin install aheno --marketplace farilyaz/ahenobarbus

There is also a smaller plugin, Aheno, in the Claude plugin directory, for Claude Code, Cowork and the Claude apps. It helps Claude find out why your Mac struggles and work more gently, with only what comes with macOS. It does not install the aheno tool.

aheno setup also connects Claude Code and Codex, so that their heavy commands take turns. No account and no admin password, and it only goes online when you run aheno update. aheno uninstall undoes everything.

Use
aheno              # how your Mac is doing, live
aheno status       # the same, printed once
aheno log          # what it held back, and why. --today sums it up
aheno mode strict  # extra careful: one heavy job at a time

Agents and scripts can ask too:

aheno check        # is there room? go, careful or wait
aheno status --json
aheno run <cmd>    # run something heavy when it is its turn
Does it work?

14 pretend agents, each with a job growing to 400 MB, on an 8 GB MacBook Air:

	Longest hang	Least memory free
without	10.4 s	10%
with	0.02 s	26%

One run each. And while memory kept moving to the disk, a pretend app in front was late with 55% of its frames, and with 1% once the jobs moved to the slower cores (medians of 4 short windows each). You trade speed for a Mac that stays usable: held-back jobs take longer. It is early, and we cannot promise that it prevents every crash. All tests, and what is not proven

More

Website · How it works · Changelog · Issues · MIT license

Tried it? aheno log --share prints how it went, without any names. Tell me, also if it did not help.

Named after the "bronze beards", the family of Nero, who is said to have played music while Rome burned. This one watches the heat.

About

Does your Mac freeze when many AI agents run in parallel? aheno is a macOS CLI and load balancer for Claude Code, Codex and other coding agents. Heavy builds and tests take turns, and slow down or pause under memory pressure, high CPU or overheating.

aheno.xyz
Topics
agent-skills
ai-agents
apple-silicon
claude-code
claude-code-plugin
cli
codex
codex-cli
coding-agents
command-line-tool
developer-tools
homebrew
load-balancer
macos
macos-cli
memory-pressure
parallel-agents
performance
process-manager
rust
Resources
Readme
MIT license
Activity
Stars
15 stars
Watchers
1 watching
Forks
0 forks
Report repository
Contributors
2
 (2)
farilyazilyas
claudeClaude
Languages
Rust
91.1%
Python
5.9%
Shell
2.4%
C
0.6%
Footer
© 2026 GitHub, Inc.
Footer navigation
Terms
Privacy
Security
Status
Community
Docs
Contact
Manage cookies
Do not share my personal information
