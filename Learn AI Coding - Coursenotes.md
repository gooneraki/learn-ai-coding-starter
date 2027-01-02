# Learn AI Coding

[View the course on Boot.dev](https://www.boot.dev/courses/learn-ai-coding)

> Master the ins and outs of agentic coding as you build a Python interpreter. Learn how to ship code at scale while maintaining an impeccable codebase.

| Course details | |
| --- | --- |
| **Chapters** | 13 |
| **Lessons** | 95 |
| **Duration** | 20 hours |
| **Author** | Boot.dev Team |
| **Contributor** | Dax Raad |

Our expert in-house course authors are tenured software developers whose love for coding is only outstripped by a love for crafting addicting lessons.

## What you'll learn

Learn to use agentic AI tools effectively as a software engineer, not just a vibe coder. You'll understand how models, tools, prompts, context, rules, skills, MCP servers, and plugins all work under the hood. Coding agents let you ship code faster than any human could before. But without a talented human developer overseeing them, AI will make codebases worse, and bad code plus AI means more bad code.

## Syllabus

### 1. Agent Harness

**11 lessons**

Install OpenCode and see how coding agents differ from chat and autocomplete, whether you run them in a terminal, a GUI, or on a remote server.

### 2. Models and Providers

**7 lessons**

Pick the right model for the job without lighting money on fire. Compare providers, token costs, reasoning models, and open-weight options you can host yourself.

### 3. Tools

**7 lessons**

Agents are only as useful as the tools they can call. Use the built-in tools, write your own, and lock things down with permissions and sandboxing.

### 4. Prompting

**8 lessons**

Write focused, well-scoped prompts, and learn when to plan, steer, cancel, or queue work while an agent is running.

### 5. Agents

**6 lessons**

Build custom agents and subagents for specific jobs, each with its own prompt, tools, step limits, and permissions. Plus, when (rarely) to touch temperature.

### 6. Context

**12 lessons**

Context is the agent's working memory, and it fills up fast. Manage sessions, compaction, forking, and undo so your agent doesn't lose the plot.

### 7. Rules

**5 lessons**

Give every agent session the same project knowledge with a well-written AGENTS.md file that you keep up to date.

### 8. Feedback Loops

**5 lessons**

Type checkers, formatters, and tests let an agent catch its own mistakes before you have to.

### 9. Skills

**8 lessons**

Package your repeatable workflows as skills, custom commands, and dynamic prompts, and figure out when a skill beats a tool or a dedicated agent.

### 10. MCP

**5 lessons**

Connect agents to outside services with the Model Context Protocol, including OAuth and code mode, without stuffing your context window full of tool definitions.

### 11. Computer Use

**6 lessons**

Let agents click around in a real browser using accessibility trees, vision models, Playwright, and Chrome DevTools.

### 12. Plugins

**7 lessons**

Extend OpenCode with your own hooks, transforms, and tools, then publish your plugin for other developers to install.

### 13. Best Practices

**8 lessons**

You're still accountable for every line an agent writes. Debug with evidence, refactor safely, ship small changes, and run multiple agents without making a mess.


## CH1: Agent Harness

### L1: Learn AI Coding

OpenCode wordmark over a dark background collage of faint developer tool logos.

AI slop is here. It's come for art, it's come for writing, and it's come for coding. That said, four years into "AI is taking your job," the need for human artists, writers, and developers remains. Why?

It's the "slop" part. LLMs are a stochastic reversion to the mean: an average of what a human expert might create given the same inputs. But averages are, well, average. Good teams want better than average.

LLMs are incredible productivity boosters if you use them with precision, judgment, and taste. This course will teach you to use agentic AI tooling effectively as a developer. We'll use OpenCode, but everything we cover also applies to tools like Claude Code, Codex, and the rest.

You Need Coding Skills
"Vibe coding" is the "practice" of generating code with AI and shipping it with near-zero oversight. It's what overly enthusiastic product managers non-developers do.

This is not a course on vibe coding! This is a course for people with at least a basic understanding of code, who want to boost their productivity. Non-technical people can also multiply their productivity with AI... but the multiplier is often negative.

Boot.dev CLI
We'll use the Boot.dev CLI to test work on your machine. The CLI has two modes:

bootdev run <id> runs checks without submitting.

bootdev run -s <id> or bootdev submit <id> submits your work and marks the lesson complete when it passes.

for Windows Users
If you try to complete this course without WSL 2 installed on Windows, you're gonna have a bad time.

Assignment
Install the bootdev CLI if you haven't already.

Run bootdev --version to confirm it works.

Run bootdev login and complete the login flow.

Submit the CLI tests.

### L2: Chat, Autocomplete, and Agents
Click to hide video

Not every AI coding tool does the same job. "Agents" became a wild buzzword over the last year, and non-technical people use the term incorrectly all the time. I think of AI-use in three buckets:

Chat explains ideas and answers questions. Whether it happens in a browser, in your editor, or on Boot.dev with Boots, it's still just a conversation with an LLM.

Autocomplete suggests the rest of the line or code block when you're writing code. This one is very editor-specific. It's about ergonomics and UX more than anything. Functionally, it's when you start typing a function name and your editor suggests the rest, allowing you to press tab to accept.

Agents are where the biggest boost in productivity has been. You interact with them conversationally inside a harness, but on each turn of the conversation they can use the harness to run commands on your machine, read and write files, run tests, and use tools to gather information. Agents handle an entire coding workflow.

Frankly, with how powerful agents have become, my chat-only and autocomplete usage has gone down dramatically. Agents are >90% of my AI coding workflow.

### L3: Installing OpenCode

OpenCode is an open-source AI coding agent. It can read your repository, edit files, run commands, and use your local dev tooling to validate its own work.

If that sounds similar to Claude Code, Cursor, or Codex, that's because it is. They all do the same thing: let an LLM work inside a real software project instead of just chatting about one.

I've used Claude Code, Cursor, and Zed's in-editor agents. They're all in the same category, but I think the OpenCode team's taste, especially around UX, is the best.

OpenCode is:

Terminal-first: Everyone on the team can use it no matter which editor they prefer.

Open-source: It has a big community contributing to it, and you can see for yourself how it works under the hood.

Provider-agnostic: It isn't tied to one AI provider (like Anthropic or OpenAI), so you can choose your favorite.

Optimized for UX: The team isn't trying to sell models, so all their energy goes into improving the agent itself.

Sloperator
In this course, we'll be working on "Sloperator," an interpreter for the SlopLang programming language. You'll use OpenCode to help you build Sloperator and learn about effective agentic AI usage. Sloperator is written in Python, but runs .slop files, which are text files containing SlopLang code.

Assignment
Get OpenCode running in Sloperator and use it to submit the lesson on your behalf.

Install OpenCode V2:

curl -fsSL https://opencode.ai/v2/install | bash

Install uv if you don't already have it:

curl -fsSL https://docs.astral.sh/uv/install.sh | bash

Restart your terminal, then confirm both tools work:

opencode --version
uv --version

Install Python 3.13 using uv if you don't already have it:

uv python install 3.13

Clone the Sloperator starter repo and cd into it:

git clone https://github.com/bootdotdev/learn-ai-coding-starter.git
cd learn-ai-coding-starter

Use uv to install the project's development dependencies (pytest, Ruff, and ty):

uv sync

Run opencode from the project's root to open its chat interface.

Tell OpenCode's pre-selected free model to:

Use uv to run examples/hello.slop using the sloperator.py interpreter. Don't change any files.

Ensure the agent runs the command and confirm the output is hello, slop.

Now you are agentic coding! The CLI run and submit commands have been replaced with a copy-pasteable prompt to tell your agent how to submit on your behalf.

Copy the Submit prompt from the test panel, paste it into OpenCode's chat, and send it. Approve the command if asked.

### L4: OpenCode Console
OpenCode Console is a suite of hosted services offered by the same team that develops the OpenCode agent. The console gives you access to a large catalog of AI coding models, some of which are free, which means you can complete this course without paying anything.

You don't have to authenticate to Console to use its free models – but we recommend it, as there are certain features that do require auth.

Of course, the OpenCode agent can also connect directly to other providers. In this course, if you don't already have a preferred provider, we recommend using OpenCode Console with a free model. If you already have a ChatGPT, Google Gemini, or other provider account, we recommend just using that.

The Connect Command
Using the /connect command inside an OpenCode session connects to a provider like OpenCode Console or ChatGPT:

/connect

The Models Command
The /models command opens the model selector, so you can search for a model and switch to it.

DeepSeek V4.1 Flash
If you don't already have a preferred provider – for example, a Claude account with an API key, or a ChatGPT account with a paid subscription – we recommend DeepSeek V4.1 Flash Free, provided through OpenCode Console.

The DeepSeek V4.1 Flash Free endpoint is available for a limited time. OpenCode states that the provider retains no request data and doesn't use it for model training. Still, don't send private information or credentials through this.

Assignment
Select a model. Using OpenCode Console is optional, but you need to use something.

Run /models in an OpenCode session in the project repo.

Search for and select DeepSeek V4.1 Flash Free and choose the high thinking variant. (Or select your model of choice.)

select DeepSeek V4.1 Flash Free

Tell OpenCode to run opencode models and confirm that you see a list of <provider>/<model> entries.

Have OpenCode submit the CLI tests from the project root. Again, you can copy-paste the prompt from the test panel.

### L5: The Unix Philosophy
Coding agents work best in projects aligned with the Unix philosophy: small tools that do one thing well, accept text input, and produce text output.

Fifty years later, text-in, text-out is still the cutting-edge interface for software engineering.

Sci-fi led us to believe AI would be binary-in, binary-out. After all, 1s and 0s are "the native language of computers". Maybe... but they're not the native language of large language models (LLMs) that are trained on cringe Reddit posts and bad GitHub code. LLMs "think" (kinda) the same way humans do.

Agent-friendly projects have:

Robust test suites

Strictly enforced styles, formatting, and (ideally) static typing

Well-organized file structures

Clear and consistent naming conventions

Well-written code and a sane architecture

Vibe-Coding Makes Agent-Hostile Projects
Ironically, the fastest way to make a project "agent-hostile" is to give a non-technical vibe-coder push access for a few hours. Slop begets slop. The better the project architecture is, the easier it is for an agent to work well. Once slop gets into the repo, agents will happily proliferate those bad patterns until the codebase becomes nearly unmaintainable.

Assignment
Have OpenCode find Sloperator's development commands and fix its formatting.

Tell OpenCode to inspect the repo and list the commands (but not run any) for:

Running a .slop program

Running tests

Formatting the code

Linting the code

Type-checking the code

Tell OpenCode to use ruff to check the formatting and tell you which file needs to be formatted. Ruff is a Python linter and code formatter, one of the dependencies you installed earlier.

Tell it to fix the formatting with ruff.

Tell OpenCode to run and submit the CLI tests from the project root.

### L6: OpenCode Config
opencode.jsonc is OpenCode's main runtime config file. It controls things like:

Providers and models

Permissions

Agents

MCP servers

Context management

For example, this config selects the opencode/deepseek-v4.1-flash-free model and forces the agent to ask for permission before ever running git push:

{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode/deepseek-v4.1-flash-free",
  "permissions": [
    {
      "action": "shell",
      "resource": "git push *",
      "effect": "ask",
    },
  ],
}

The $schema field gives compatible editors validation and autocomplete features.

And if you didn't know, JSONC is "JSON with Comments" (and trailing commas). Alternatively, you can use opencode.json if convenience change is scary.

Global vs. Project Config
OpenCode merges configuration from multiple locations. Your personal, global config is stored in your home directory:

~/.config/opencode/opencode.jsonc

Then you can optionally also have a project-level opencode.jsonc in a repo's root for shared project-specific settings. Project values override matching global values, while unrelated settings from both files remain active.

Should You Gitignore the Config?
Project-level configuration is designed to be checked in. We made it so that you can avoid putting credentials in there. It's for things that you want to apply for your whole team. Any personal settings should go in your global config.

Substitution
Use {env:VARIABLE} or {file:path} to substitute credentials without committing them. For example:

{
  "providers": {
    "anthropic": {
      "settings": {
        "apiKey": "{env:ANTHROPIC_API_KEY}",
      },
    },
    "openai": {
      "settings": {
        "apiKey": "{file:~/.secrets/openai-key}",
      },
    },
  },
}

Assignment
Configure OpenCode to ask for permission before running your bootdev CLI checks.

1. Tell OpenCode to create opencode.jsonc in the Sloperator project root. Have it add this new rule to the end of the permissions array, preserving existing settings and leaving all other permissions unchanged:

- "action": "shell"
- "resource": "bootdev run *"
- "effect": "ask"

2. Tell OpenCode to show you the diff. Review it to make sure it matches your expectations.

3. Ask OpenCode to run the lesson. Confirm that it asks for permission before running bootdev run.

4. Choose Allow once, then confirm the checks pass.

Config changes should apply without restarting OpenCode. OpenCode watches its config files and hot reloads them after a file save. This includes agents, commands, skills, MCP servers, and plugins. However, if you need to be sure, use /reload to reload the configuration without restarting OpenCode.

Submit the tests with OpenCode.

You may change the ask requirement to allow after passing this lesson.

### L7: CLI Config
The opencode.jsonc file configures the OpenCode agent, but CLI- and TUI-specific preferences are stored in cli.json:

~/.config/opencode/cli.json

It controls things like:

Theme choices

Keybindings

Diff display

Scroll behavior

A basic cli.json might look like this:

{
  "theme": {
    "name": "tokyonight",
    "mode": "system"
  },
  "scroll": {
    "speed": 2,
    "acceleration": true
  },
  "diffs": {
    "view": "auto",
    "wrap": "word"
  }
}

You often won't interact with this file directly, but OpenCode automatically modifies it when you use commands like /settings.

Don't worry about committing this file. cli.json lives in your global config directory, outside any specific project.

#### Quiz Explained
Let's break down both questions and why those answers are correct:

Question 1: You should commit your cli.json file in your project repo.
Answer: False

Location: The cli.json file is stored at ~/.config/opencode/cli.json. That tilde (~) represents your user home directory, which is completely outside any Git repository or project folder you work in.

Personal preferences: This file contains global user interface settings like your preferred color theme, scroll speed, and diff view preferences. These are unique to you and your machine, not properties of a specific codebase.

Project configs vs. CLI configs: Project-level settings belong in files like opencode.jsonc inside the project root, whereas personal tool preferences stay in your global config folder.

Question 2: The cli.json file is human-readable, so you can edit it yourself.
Answer: True

Format: The file uses standard JSON (.json), which is a plain-text, key-value data format designed specifically to be readable and editable by humans.

Editing: While OpenCode can update it automatically through commands like /settings, you can also open ~/.config/opencode/cli.json in any text editor and adjust keys like "theme" or "scroll" manually whenever you like.

### L8: OpenCode Run
The opencode command opens the full-screen TUI, which is how I use OpenCode 90% of the time. However, sometimes you don't want to chat, you just need a single response. For example, scripts and one-off prompts don't need the interactive UI.

opencode run sends a prompt to the agent and returns its response directly:

opencode run "Explain how our auth middleware works"

In this mode, the agent can still read files, run tools, and use the project's configuration, but it won't open the TUI.

Any permission requests that need an interactive approval will be rejected in this mode.

Standard Output
Assistant messages go to stdout, while progress and tool activity go to stderr, making shell redirection useful:

opencode run "Summarize this project" > project-summary.md

You can also use --format json if another program needs structured events instead of plain text.

Sometimes I like to have one model do an "adversarial review" of another model's work before I look at it. I just instruct my agent to use opencode run --model <model> to run a different model when it's done for a second opinion. I'll explain model selection later.

Assignment
Use opencode run to add a SlopLang example that prints the result of 1 + 2 * 3.

Run the following in a terminal in the project root:

opencode run "Read docs/spec.md and examples/hello.slop. Create a new examples/arithmetic.slop file that prints the result of 1 + 2 * 3. Change only that example. Run it, confirm it prints 7, and run uv run pytest tests/test_examples.py -q."

Review examples/arithmetic.slop and the command output. Confirm the example calculates 1 + 2 * 3, prints 7, and the example tests pass.

If it needs a correction, send another prompt:

opencode run --continue "Describe the correction here"

Tell OpenCode to run and submit the CLI tests from the project root.

In SlopLang, the hallucinate function is the same as Python's print function, and the ✨ emoji is the statement terminator (like a semi-colon in C).

### L9: GUI Clients
OpenCode isn't just a TUI. The agent itself is a server running in the background on your machine, and the TUI is just a client that connects to it. And OpenCode ships three types of clients:

The TUI, which is the opencode command you already know.

The Web UI, which runs in your browser.

The Desktop App, which is a native app for macOS, Windows, and Linux.

The Web UI
To use OpenCode in the browser, just generate a pairing link with the pair command:

opencode pair

This starts the shared background service if it wasn't already running, and gives you a link to open:

Terminal output from opencode pair: a localhost connect link that works once and expires in 5 minutes, ssh -L port forwarding instructions for SSH use, and a hint to run opencode service set hostname 0.0.0.0 for other devices.

You can stop the background server with opencode service stop, but I recommend just leaving it on even when you're not actively using OpenCode – it's lightweight and means your next session will start instantly.

The Desktop App
OpenCode Desktop is a native app for Linux, macOS, and Windows. We won't be using it in this course, but it's good to know it exists.

It renders the same interface as the web UI, and it connects to the same background service. It allows for the things a browser tab isn't allowed to do:

Native file and folder pickers

Pasting screenshots straight from the clipboard

Dragging in a file so the agent gets its real path

"Reveal in Finder" (or the equivalent on Windows or Linux) and one-click open in VS Code, Cursor, Zed, or Ghostty

Auto-updates, instead of re-running the install script

Picking a Client
Client	Good at	Tradeoff
TUI (opencode)	Scripting, automation, SSH, speed	Weakest for large diffs or anything overly visual
Web UI (opencode pair)	Reachable from your phone, comfortable review UI	The browser can't touch your filesystem natively
Desktop	Native file handling and editor handoff, auto-updates	Doesn't run on a phone or in a terminal
I use all 3: TUI for code-heavy work. Web for mobile. Desktop (very occasionally) for tasks that require native file handling or lots of images.

Assignment
Use the Web UI to add a SlopLang example that prints the result of (1 + 2) * 3 (notice we added some parentheses!).

Windows (WSL 2) Users
WSL users may need to change the default port of the background service. Run these commands and follow the displayed link:

opencode service set port 28894
opencode service restart
opencode pair

If the pairing link immediately says it's expired, run opencode pair again and paste the new URL into your browser instead of following it.

Under "Projects," open the Sloperator repo. If it isn't listed, click the folder icon and select your project directory.

OpenCode web UI home: a Projects sidebar with learn-ai-coding-starter selected and a folder icon to add a project, a Greeting session under Today, and a New session button; red boxes highlight the folder icon and New session.

Check the model selector before sending your first prompt. Select DeepSeek V4.1 Flash Free (or your preferred model from earlier). The Web UI may start with a different model selected than the TUI.

Tell the agent to create a new examples/grouping.slop file that prints the result of (1 + 2) * 3.

Review the file, then have the agent run it, along with uv run pytest tests/test_examples.py -q. Confirm that the program prints 9 and the tests pass.

In the web UI, tell OpenCode to run and submit the CLI tests from the project root.

Linux / macOS Users
Run opencode pair and follow the displayed link. If the pairing link immediately says it's expired, run opencode pair again and paste the new URL in your browser instead of following it.

Under "Projects," open the Sloperator repo. If it isn't listed, click the folder icon and select your project directory.

OpenCode web UI home: a Projects sidebar with learn-ai-coding-starter selected and a folder icon to add a project, a Greeting session under Today, and a New session button; red boxes highlight the folder icon and New session.

Check the model selector before sending your first prompt. Select DeepSeek V4.1 Flash Free (or your preferred model from earlier). The Web UI may start with a different model selected than the TUI.

Tell the agent to create a new examples/grouping.slop file that prints the result of (1 + 2) * 3.

Review the file, then have the agent run it, along with uv run pytest tests/test_examples.py -q. Confirm that the program prints 9 and the tests pass.

In the web UI, tell OpenCode to run and submit the CLI tests from the project root.

### L10: Mobile Usage
One of the best parts of AI coding is that it makes remote coding way more accessible, even on your phone.

Before agents, if I wasn't at my personal computer, I just didn't code – it was too painful. Now, if my agent finishes a task while I'm AFK, I check the output on my phone and send the next prompt immediately. I'm not as productive as I am at my computer, but it's nice to be able to keep up momentum.

Some of us find this vaguely dystopian, but we may as well embrace the future.

The architecture for mobile use is simple:

Your agent runs on your local computer

The GUI (chat interface) runs on your phone

They connect through an (optionally self-hosted) OpenTunnel connection

Connections through OpenTunnel are end-to-end encrypted. If you really want control of the connection, you can even self-host OpenTunnel on your own server, though that takes more setup, of course.

Assignment
Let's get you coding from your toilet.

Create an OpenTunnel connection in a new terminal (this can take a minute or two to create):

opencode pair --remote

Try scanning the QR code with your phone. You may need to enable scanning in your phone settings.

OpenCode's mobile Connect to a server screen: a pairing link field, Connect and Scan QR code buttons, and a note to run opencode pair on the server's computer.

It should contain a link that looks like https://...opentunnel.xyz/auth/connect/.... If your phone displays JSON or says "The app was not found on your device", you will have to manually copy the URL.

Scan the QR code again to log in if needed.

Start a new session on your computer, ask "What's the meaning of life?"

On your phone, open that same session, and ask a follow-up, "When did it change from 42 to 6-7?"

Notice that your terminal mirrors your phone's session, and vice versa! When you're done, turn off remote pairing:

opencode service set remote false

#### Quiz Explained
Public Wi-Fi networks (like at Starbucks) are generally untrusted because anyone else on the same local network could potentially inspect unencrypted traffic passing through the air or the router.

However, OpenTunnel uses end-to-end encryption (E2EE):

Traffic is encrypted before it leaves your device: The data sent between your phone and your computer (the server running the agent) is encrypted with keys that only those two endpoints hold.

Intermediate networks can't see the contents: To Starbucks Wi-Fi, malicious actors on the local network, or even the OpenTunnel relay servers in the middle, the traffic looks like unintelligible gibberish. They can see that data packets are moving, but they cannot read the prompts, responses, or code.

The only requirement is endpoint trust: Since the transit path is cryptographically secured, the security model depends entirely on trusting the two endpoints—specifically the server your agent is running on and your client device. As long as the server itself isn't compromised or malicious, using an untrusted public network does not compromise your session.

### L11: Remote Server
You can also use a remote computer to run your OpenCode sessions. It doesn't need to be your local machine, it can be a cloud VM, a Raspberry Pi, or any other computer you have access to!

To set up OpenCode on another server, ssh into it and run the following command to start the OpenCode server:

OPENCODE_PASSWORD="<password>" opencode serve --hostname 0.0.0.0 --port 4096

OpenCode prints its listening address, and you can stop the server anytime with Ctrl+C.

Connect to the Remote Server
Then, to connect to the remote server from your local machine, run:

OPENCODE_PASSWORD="<password>" opencode --server http://<hostname>:4096

Replacing the <password> and the <hostname> with your own, of course.

Then, file access and shell commands run on the host machine with the server user's permissions. Be sure to use an encrypted connection like Tailscale or an SSH tunnel; a password alone still does not encrypt regular HTTP traffic.

You may have heard of OpenClaw, a harness that integrates with messaging apps like Slack and Discord, and which can use OpenCode under the hood via the Agent Client Protocol (ACP). While it's out of scope for this course, I just want to point out how we're using it internally. Here at Boot.dev, we have a read-only OpenClaw agent running 24/7 on a private cloud VM.

This allows me to @BootsAgent in Discord and ask, "How many users signed up yesterday?" or "What's the failure rate for lesson 5.4 of the Python course?" and get a quick answer in a shared team channel!

#### Interview with Boots
Sloperator is checked out on a remote machine.
Which commands are used to securely connect your laptop's OpenCode TUI to an agent on the remote machine? Explain where you'd start the server and whose machine and permissions the agent uses.

#### Inteview expected response
First, SSH into the remote machine, navigate to the Sloperator repository's root directory, and start the OpenCode server:

```
OPENCODE_PASSWORD="<password>" opencode serve --hostname 0.0.0.0 --port 4096
```

Then, from your laptop, connect to the remote server:

```
OPENCODE_PASSWORD="<password>" opencode --server http://<hostname>:4096
```

The hostname belongs to the remote machine, and both commands use the same password.

The agent runs on the remote machine, accessing its files and executing commands with the server user's permissions.

Since a password alone does not encrypt HTTP traffic, use an encrypted connection such as Tailscale or an SSH tunnel to communicate securely.

#### Interview expected response from Boots
Boots is expecting you to satisfy the acceptance criteria:

- Run `opencode serve` in the Sloperator project directory on the remote machine to start the host server
- Run `opencode --server` on the client with the connection details to get a new session connected to the server

The student should also demonstrate a basic understanding of best security practices like not exposing the server
on the public internet, and using a strong password on a secure network or with an encrypted connection.

## CH2: Models and Providers
### L1: Providers and Models
OpenCode is an agent. The "brain" behind it (scare-quotes intended) comes from the provider and the model you connect it to. If you don't understand the distinction, discussions about AI-tools can get dumb fast.

You'll hear people say stuff like, "Claude is sooo much better than Gemini," and then, when asked which model, they'll say, "I don't know, I just use the Claude app."

Claude Fable 5.1 (slow, expensive, powerful) and GPT-6 Luna (cheap, fast, less powerful) are very different and have different purposes. It's very important to know the strengths and weaknesses of the models you're using.

Provider vs. Model
A provider is the service OpenCode uses a model through, like OpenAI, Anthropic, Google, or OpenCode Go.

A model is the specific LLM you use through that provider, like gpt-6.2-sol, claude-sonnet-5-5, gemini-4-neon, or deepseek-v4.1-flash-free.

In OpenCode's config, the full model ID uses the format provider_id/model_id:

opencode/deepseek-v4.1-flash-free

openai/gpt-6.2-sol

anthropic/claude-sonnet-5-5

So when you choose a model in OpenCode, you're really choosing a provider/model pair.

The same model can be available through several different providers. The company that trained it isn't necessarily the provider you access it through. For example, anthropic/claude-sonnet-5-5 and opencode/claude-sonnet-5-5 are both valid provider/model pairs.

Why It Matters
Model determines raw capability. Provider determines the experience around that capability, things like authentication, pricing, rate limits, latency, uptime, and privacy promises.

Assignment
Tell OpenCode to set the "model" field in your opencode.jsonc (which sets a "default" model for your project) to the model you plan to use for this course.

Review the diff to confirm the default model was set correctly.

Tell OpenCode to run and submit the CLI tests from the project root.

### L2: Model Costs
Although you might be using DeepSeek V4.1 Flash Free in this course (or another model of your choice), it's not my daily driver for most coding work.

Click to hide video

Every couple of weeks, it feels like a new SOTA (state-of-the-art) model drops. At the time of writing, some representative top-end models are:

Developer	Model	Input Cost (1M Tokens)	Output Cost (1M Tokens)
OpenAI	gpt-6.3-astra	$8.00	$40.00
OpenAI	gpt-6.2-sol	$2.00	$10.00
Anthropic	claude-fable-5-2	$8.00	$40.00
Anthropic	claude-opus-5-5	$4.00	$20.00
Google	gemini-4-carbon	$4.00	$20.00
Prices are in USD per 1 million tokens at standard API rates with uncached input and the base context tier, verified December 11, 2026 against OpenAI, Anthropic, and Google; other providers may charge different rates for the same model.

SOTA models, in addition to being powerful, tend to be expensive and slow(ish).

Input tokens are generally much less expensive than output tokens, and are cached aggressively, further reducing costs. That said, the volume of input tokens when coding tends to be massive, so they can still dominate the overall bill compared to output tokens.

Cheaper Models
Move down the price curve a bit and you usually also move up the speed curve. A few cheaper models worth knowing about:

Developer	Model ID	Input Cost (1M Tokens)	Output Cost (1M Tokens)
OpenAI	gpt-6-luna	$0.10	$0.50
Anthropic	claude-haiku-5-5	$0.10	$0.50
Google	gemini-3.8-flash	$0.75	$3.75
MiniMax	MiniMax-M3	$0.30	$1.20
Claude Haiku 5.5's base pricing applies to prompts up to 100,000 tokens; above that, input costs $0.50 and output costs $2.50 per million tokens.

Google's introductory pricing for Gemini 3.8 Flash lasts through December 31, 2026, then rises to $1.50/$7.50.

MiniMax's standard pricing, verified November 2, 2026, applies to inputs up to 512K tokens; above that, input costs $0.60 and output costs $2.40 per million tokens.

#### Quiz Explained
Let's break down both questions and why those answers are correct.

Question 1: Token Cost Calculation
If you're paying $3 per million input tokens, how much would 100,000 input tokens cost without caching?

Pricing is given per 1,000,000 tokens. To find the cost of a smaller amount:

Determine what fraction of 1 million tokens you are using:

100,000
1,000,000
=
1
10
=
0.10
1,000,000
100,000
​
 = 
10
1
​
 =0.10
So 100,000 tokens is exactly 10% of 1 million.

Multiply that fraction by the per-million rate:

0.10
×
$
3.00
=
$
0.30
0.10×$3.00=$0.30
Alternatively, you can calculate the cost per single token first:

Cost per token: 
$
3.00
1,000,000
=
$
0.000003
1,000,000
$3.00
​
 =$0.000003

Cost for 100,000 tokens: 
100,000
×
$
0.000003
=
$
0.30
100,000×$0.000003=$0.30

Question 2: Why Input Tokens Dominate Agentic Costs
Why do input token costs tend to matter more than output token costs, when it comes to agentic coding?

Output tokens are typically several times more expensive than input tokens per unit (for example, $40/1M output vs. $8/1M input). However, coding agents operate by reading and re-reading large amounts of context:

An agent inspecting a codebase must ingest entire files, documentation, previous tool outputs, system prompts, and conversation history.

On every turn of an agent loop, that entire context window (often tens or hundreds of thousands of tokens) is sent as input again.

In contrast, the agent's output on each step is usually relatively short—a shell command, a tool call, or a small code diff.

Because the volume of input tokens dwarfs the volume of output tokens by such a wide margin, input costs usually dominate the total bill despite having a lower rate per token.

### L3: Open-Weight Models
Have another look at this "cheaper models" table using the developers' current API prices:

Developer	Model ID	Input Cost (1M Tokens)	Output Cost (1M Tokens)
OpenAI	gpt-6-luna	$0.10	$0.50
Anthropic	claude-haiku-5-5	$0.10	$0.50
Google	gemini-3.8-flash	$0.75	$3.75
MiniMax	MiniMax-M3	$0.30	$1.20
Claude Haiku 5.5's base pricing applies to prompts up to 100,000 tokens; above that, input costs $0.50 and output costs $2.50 per million tokens.

Google's introductory pricing lasts through December 31, 2026, then rises to $1.50 input and $7.50 output per million tokens.

MiniMax's standard pricing applies to inputs up to 512K tokens; above that, input costs $0.60 and output costs $2.40 per million tokens.

The MiniMax-M3 model is open-weight, as is qwen3-coder. That means the numerical parameters, the "weights," are available to download and run.

It's kind of like open-source software... but not quite. The training data and training process can still be private. So, while you can run and fine-tune the model, reproducing it from scratch isn't really possible without the code and data used to train it.

What Are Weights?
This isn't a course on LLM architecture, but at a high level the process looks like this:

Gather a massive dataset – Reddit posts, GitHub repos, tweets, Wikipedia articles, etc.

Run that text through a training process that adjusts the model's internal parameters, its "weights," to reduce prediction error.

The end result is a giant file full of numbers that encode the patterns the model learned during training.

Then, to use the model, you feed it input text and it generates output based on those learned patterns.

When people talk about "AI costs," they usually mean one of two things:

Training costs: the cost of turning the training data into model weights. This is a massive upfront expense for labs like Anthropic and xAI – sometimes hundreds of millions of dollars for a frontier model.

Inference costs: the cost of using the trained model to generate predictions. This is what you're paying for when you use OpenCode Go or any other provider to code with AI.

For an AI lab to turn a profit, they'd need to charge users enough to cover the costs of running their models (inference) and to recoup development/training costs. So far this has proven quite difficult!

#### Quiz Explained
Here is why each of those answers is correct:

What are a model's weights?

Answer: The numbers that represent what the model knows

Why: During training, a model processes massive amounts of text and adjusts its internal numerical parameters—its "weights"—to get better at predicting the next token. The final result is a giant file of numbers that encodes all the patterns and knowledge the model learned.

What does it mean for a model to be open-weight?

Answer: Its trained parameters are available to download.

Why: "Open-weight" specifically means the developers have made those trained numerical parameters available for anyone to download, run, and fine-tune. It is different from being fully open-source, because the training data and training code used to create those weights can still be kept private.

Which is the most expensive?

Answer: Training the LLM

Why: Turning raw training data into model weights requires massive amounts of compute power and time, often costing hundreds of millions of dollars upfront for frontier models. By comparison, inference costs (like processing a system prompt or generating 10 million tokens) and downloading an already-trained model are orders of magnitude cheaper.

### L4: Self-Hosting Models
You don't have to use a provider like OpenCode Console. You can be your own provider by self-hosting an LLM. But running an LLM on your machine is a bit harder than self-hosting most "normal" software. The upside is privacy, control, and no per-token billing. The downside is more setup, weaker models (usually), and hardware constraints.

The biggest practical bottleneck is usually VRAM, your GPU's memory. Model weights have to fit somewhere, and bigger models with large context windows increase memory pressure fast.

You'll hear models described as "X billion parameters." That's a (very) rough indicator of model capacity, but it's not a true quality score. For example, here are two open-weight models:

Model family	Public parameter info
MiniMax M3	~428B total / 23B active (source)
Qwen3 Coder	480B total / 35B active (source)
At 16 bits per parameter, 1 billion total parameters requires about 2 GB of memory... so MiniMax M3's 428 billion parameters would require about 856 GB just to store the weights, before any additional inference overhead.

So you can see why most self-hosters run smaller models, often quantized to use less memory.

Don't treat "VRAM required" as one fixed number. It depends heavily on quantization, context length, batching, and inference engine settings.

Self-Hosting With OpenCode
In OpenCode, local/self-hosted usage is often done via:

LM Studio

Ollama

llama.cpp / llama-server

The most practical route is usually a dedicated inference server on your local network, likely on a different machine from your dev box. That machine runs the model and exposes an API endpoint through something like LM Studio. Then you point OpenCode at that endpoint:

{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "lmstudio": {
      "settings": {
        "baseURL": "http://<gpu-host>:1234/v1",
      },
    },
  },
}

Replacing <gpu-host> with your inference server's hostname or IP address.

#### Interview with Boots
Boots
You're working on Sloperator, a public project with no private data. You just swapped a Black Lotus MTG card for a laptop with 16 GB RAM and no dedicated GPU, and you have reliable internet and $20/month to spend.
Would you use a local model or a hosted provider? Explain the tradeoffs and one change that might reverse your choice.

#### Interview expected response
I would choose a **hosted provider** because:

- The laptop's 16 GB of RAM and lack of a dedicated GPU limit it to smaller, generally less capable local models.
- The project is public and contains no sensitive data, so privacy is not a major concern.
- Reliable internet and a $20 monthly budget make a hosted provider practical.

Self-hosting offers greater privacy, more control, and no per-token billing, but comes with hardware constraints, additional setup, and potentially weaker models.

I would reconsider self-hosting if I had access to a powerful GPU with sufficient VRAM or if the project contained sensitive data, making privacy and control a higher priority.

#### Interview expected response from Boots
Boots is expecting you to satisfy the acceptance criteria:

The student should point out something along the lines of:
- Since powerful local models require more resources than they have available, a hosted provider is the only practical choice.
- However, they might use a local model if they had better hardware and needed to keep their data private.

### L5: Reasoning Models
A bit before GPT-4 dropped, researchers figured out that if you tell a model to "explain your reasoning," it gets waaay better at hard problems. This showed up in early chain-of-thought prompting experiments and turned out to be weirdly effective for math, logic, and complex coding problems.

It's funny that this "breakthrough" was basically: "Hey, what if we let the model, you know, burn more tokens think longer out loud?" No new architecture, no fancy math – just let it ramble a bit before answering. While it's slower (and more expensive), it can also genuinely solve problems that it would fail on before.

It's Built Into APIs
At its core, chain-of-thought started as a prompting trick. The big providers have since turned that idea into a first-class API feature. You can set a "reasoning effort" level that tells the model how much thinking budget to spend before answering.

OpenCode exposes that tuning through variants. A variant is a named configuration for a given model that changes settings like reasoning effort, thinking budget, and "verbosity" (how detailed the responses are).

Variant names are model-specific, so low, high, or max may or may not exist for each model. OpenCode makes it easy by showing only the variants available for the model you've selected.

You can also define or override variants explicitly in your OpenCode config:

{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "openai": {
      "models": {
        "gpt-6.2-sol": {
          "variants": [
            {
              "id": "poindexter",
              "settings": {
                "reasoningEffort": "high",
                "textVerbosity": "high",
              },
            },
            {
              "id": "grug",
              "settings": {
                "reasoningEffort": "low",
              },
            },
          ],
        },
      },
    },
  },
}

Stick with the default variant most of the time. If you need to, you can use Ctrl+T to cycle through the available variants, or /thinking to select one from a list.

OpenCode's prompt footer reading Build, DeepSeek V4.1 Flash Free OpenCode, and high, with high in orange as the selected reasoning variant.

Fast Mode
OpenAI also offers a "fast mode," and Claude now has it too, which tells the provider to process tokens more quickly, but at a higher price per token.

If you're on some kind of subscription plan, and you're not using up your quota... use fast mode. Simple as.

Assignment
Use high reasoning (if your model supports it) to fix a bug with how Sloperator interprets negative division. This SlopLang code:

hallucinate(-7 / 2)✨

prints -4, but it should truncate toward zero and print -3 instead.

Confirm that your selected thinking variant is high. If needed, use Ctrl+T to set it.

Tell OpenCode to fix the negative division bug, and only that bug. There's other bugs for other lessons to fix.

Review the diff of the changes.

Tell OpenCode to run and submit the CLI tests from the project root.

After submitting, use Ctrl+T again (if needed) to return to your usual thinking variant. For DeepSeek V4.1 Flash Free, stick with high.

### L6: Payment Strategies
If you're not self-hosting, then you're using someone else's electricity and hardware to run an LLM. If you want serious LLM access for daily coding work, you've gotta pay for it. There are really only two ways to pay:

Pay-per-token API access via provider keys and /connect

Subscription-based provider access, for example ChatGPT Plus/Pro, Gemini AI Ultra, or Claude Max

Pay Per Token
With pay-per-token pricing, every request has a direct unit cost. Base-tier, uncached prices from OpenCode Console are, at the time of writing:

Model	Model ID	Input (per 1M)	Output (per 1M)
DeepSeek V4.1 Flash Free	deepseek-v4.1-flash-free	Free	Free
GPT 5.6 Sol	gpt-5.6-sol	$4.00	$20.00
Claude Opus 5	claude-opus-5	$5.00	$25.00
Claude Fable 5.1	claude-fable-5-1	$10.00	$50.00
Usage-based pricing may be the most cost-effective option if you're not using many tokens and you're using cheaper models. Pay-per-token is also typically the only option when you build AI into a live product, such as your favorite baked-salmon-loving bear.

Subscription Access
Many providers also offer subscriptions for coding, but the tools they support vary by plan. Subscriptions simplify billing and reduce the chance that you accidentally light a ton of money on fire, but there are tradeoffs:

Some high-tier subscriptions cost around $100-$500/month, which is a lot if you aren't using at least that much API-equivalent value.

Subscriptions are not actually unlimited. They are still throttled and rate-limited. That said, if you're coding regularly, they can save you a lot of money. I get well over $1,000 of usage out of my $200/month subscription, so for me it's a no-brainer.

#### Quiz Explained
1. A model subscription guarantees unlimited usage. The answer is False. The lesson says subscriptions are still throttled and rate-limited. They're priced as a flat fee for a large amount of usage, but there's a ceiling on it.

2. If you self-host an open-weight model, which costs do you cover? The answer is your own hardware and electricity. When you self-host, you run the model on your machine, so you pay for the computer (or GPU) and the power it draws. You don't pay the model developer per token or a subscription, and the training data cost was already paid by the developer before the model was released.

3. For occasional use of a paid model, which payment option is most cost-effective? The answer is pay-per-token. You're charged only for the tokens you actually send and receive, so light use costs very little. A monthly subscription is a fixed fee you pay whether you use it or not, so it only makes sense when your usage is heavy enough to be worth more than that fee. The lesson notes that pay-per-token is most cost-effective when you aren't using many tokens and are using cheaper models.

### L7: Cost Effectiveness
With each new prompt, you can quickly switch models with /models and variants with ctrl+t. Those are your two main levers for controlling cost.

More complex task? Smarter model, higher reasoning.

Less complex task? Cheaper model, lower reasoning.

You can waste a lot of time micromanaging this on every prompt. I just use a sane default for most work.

Monitoring Costs
As you're watching OpenCode do its thing, keep an eye on the right sidebar's "Context" section. You'll see something like this:

Context
147,529 tokens
37% used
$5.56 spent

This tells me that my current session, OpenCode's term for a conversation, has an estimated token (API) cost of $5.56 so far, which is not necessarily what you pay under a subscription due to the subsidy.

I/O and Compute Aren't Expensive
Many developers new to AI assume time = money in coding sessions. Not really. OpenCode can spend a lot of time on a task without creating a huge inference bill. You pay for tokens, not time.

For example, these things can take a while without adding much inference cost:

Running computationally heavy test suites

Executing SQL queries that take a long time to return

Making many long-running network calls

#### Quiz Explained
Here is a breakdown of why each answer is correct:

Question 1: Long turns always cost more money than short turns.
Answer: False

In AI tooling like OpenCode, you pay for API inference, which is billed based on tokens (input and output text/code), not time. A turn might take 10 minutes because it's running a slow test suite or waiting on network requests, but produce very few tokens. Conversely, a short turn that generates thousands of tokens of code in seconds could cost significantly more. Because time elapsed does not directly correlate with token usage, long turns do not automatically cost more.

Question 2: Using a pay-per-token API, what costs money while OpenCode runs tests?
Answer: Tokens

API providers only charge for the data sent to and received from the model. While tests run on your local machine or server, the execution time, compute, and passed/failed results themselves do not generate API charges. The only thing billing your API account is the tokens sent back and forth (such as test output fed back into the model's context or new prompts).

Question 3: How should you choose your model and reasoning level?
Answer: Start with a sensible default and adjust when the task calls for it.

Constantly micromanaging models and reasoning parameters for every single prompt wastes time and developer focus. Conversely, locking yourself to either extreme (always using the most expensive reasoning model or always using the cheapest, weakest one) either drains your budget unnecessarily or harms code quality. Picking a reliable, well-rounded default for general work and bumping up to higher reasoning only for thorny problems strikes the right balance between cost and efficiency.

## CH3: Tools
### L1: Tools
Tools are how an agent does stuff, rather than just talking about stuff.

Without tools, an LLM can only respond with text in a chat window. Sure, it can suggest that you run a command, describe a refactor, or explain how to debug something, but it can't actually do it for you.

With tools, it can.

What Is a Tool?
A tool is essentially a function the model is allowed to call. For example, OpenCode comes with a read tool that lets the model read files.

How Do Agents Use Tools?
The agent harness, OpenCode, tells the agent about the tools in its prompt:

Which tools are available

What each tool does

What arguments each tool accepts

If the model wants to read a file, for example, it has to generate a tool call: a structured request using JSON. It includes the tool name and arguments, kinda like this:

{
  "tool": "read",
  "args": {
    "path": "internal/api/handlers.go"
  }
}

OpenCode parses that request and calls the read tool with the supplied arguments, such as the file path.

Then OpenCode responds to the model with the file contents.

The model can then use that information to respond to you or choose another tool call. The model didn't actually call the tool. The harness did.

#### Quiz Explained
Let's break down both questions and see how the agent workflow operates under the hood!

Question 1: Who executes a tool call generated by the model?
Answer: The agent harness

An LLM is ultimately just a text generator (a next-token prediction model). It doesn't have an operating system, a network connection, or disk access of its own. It cannot run commands, make HTTP requests, or read files directly.

When an LLM wants to use a tool, it outputs structured data (usually JSON) specifying:

Which tool it wants to call.

What arguments to pass to that tool.

The agent harness (such as OpenCode) is the actual program running on your machine or server. It reads the model's output, recognizes that the model requested a tool call, and runs the corresponding code or system command. Once executed, the harness captures the output.

Question 2: What happens to a tool's result?
Answer: It becomes context the model uses on the next turn.

Once the agent harness finishes running the tool (for example, reading a file or running a shell command), it takes that result and injects it back into the conversation history as a new message.

It doesn't update the model's weights: fine-tuning or training weights is a separate, computationally heavy process, not something that happens during a regular chat.

The user doesn't need to manually copy and paste anything because the harness handles the round trip automatically.

On the very next turn, the model receives the conversation history containing its original request plus the tool's result. With that new context in mind, it can either answer your question or decide to call another tool!

### L2: Built-in Tools
OpenCode has some built-in tools that you don't need to install yourself. The most important ones for day-to-day coding are:

read, glob, and grep for gathering context

edit, write, and patch for changing files

shell for running commands

webfetch and websearch for fetching pages and searching online

question for asking you clarifying questions (which displays a custom selector UI)

skill for loading reusable SKILL.md files (we'll cover these later)

A good agent harness makes it seem like the LLM is interacting directly with files and tools on the system, but it's still ultimately just text-in, text-out!

Assignment
Watch OpenCode use its tools to add a precedence test for Sloperator, meaning mathematical operations happen in the correct order. For example, 2 + 5 * 3 should evaluate to 17, not 21 (multiply first).

Tell OpenCode to find where Sloperator decides that * happens before +, and to add a test in tests/test_precedence.py confirming that multiplication happens before addition.

Watch which tools it uses to find, read, and change the code.

Tell OpenCode to run and submit the CLI tests from the project root.

### L3: Specialized Tools
It's tempting to think:

Bash can do almost anything, so what's with all these specialized tools like webfetch and read?! Why not just curl and cat?

In practice, specialized tools are nice because:

They give the model a cleaner interface.

You can control their availability and versioning in the agent.

They return more structured output.

They let you control permissions more tightly.

In other words, the agent's developers can shape a tool specifically for coding work. For example, webfetch:

Can convert HTML responses into Markdown, which is MUCH more token-efficient

Is permission-aware

Has built-in timeouts and size guards

As another example, OpenCode's grep tool is not just the Unix grep command or even the modern ripgrep.

It does use ripgrep under the hood, but it's also permission-aware, workspace-aware, and returns results in a shape that's better for the model.

Bash Is the Fallback
All that said, specialized tools are not a replacement for the shell tool. Your shell is still the critical escape hatch. It's how your agent can do seemingly anything on your command line, even when no dedicated tool exists.

Assignment
Tell OpenCode to find and fix the typo in unexpected charcter in Sloperator's error messages. Watch which tool it uses to locate the text.

Then tell OpenCode to run and submit the CLI tests from the project root.

### L4: Custom Tools
Plugins can register custom tools when OpenCode's built-in tools can't handle a specific job.

Once a custom tool is set up, it participates in the same tool system as the built-ins.

When Should You Make a Tool?
Custom tools are useful for specialized actions the agent performs repeatedly:

Querying an internal database safely

Calling a project-specific API

Wrapping a complicated script behind a simpler interface

Looking up metadata from a system the repo depends on

The main benefit is a clean, task-specific interface instead of forcing the agent to reinvent the same script every time it needs that action.

Every OpenCode custom tool comes from a plugin. Defining a new tool for a project/repo just means adding a small plugin file under .opencode/plugins/.

#### Quiz Explained
The core reason this is the best answer comes down to efficiency and predictability.

When an agent needs to do something specialized—like querying an internal database or calling a bespoke project API—it could theoretically try to write and run a shell script on the fly every single time. However, that approach has major drawbacks:

Reinventing the wheel: Writing custom scripts from scratch for each interaction burns tokens and introduces opportunities for syntax or runtime errors.

Inconsistent parameters: Without a defined tool schema, the agent might guess arguments or format commands differently each time.

By creating a custom tool, you define:

A consistent interface: Exactly what parameters the tool accepts and what output it returns.

Repeatability: A reliable, tested wrapper the agent can call over and over whenever that specialized task arises.

Looking at why the other options don't fit:

A one-off command: If an action only happens once, building and registering a dedicated plugin tool is overkill; the agent can simply run a bash command.

A reusable checklist: Checklists guide instructions or steps (often better suited for system prompts, rules, or documentation), not executable functionality.

A larger context window: Custom tools don't change the model's architectural context limits.

### L5: Create a Custom Tool
Like other OpenCode config, tools (and the plugins that define them) can be project-specific or apply to all your personal projects:

Project-specific tools go in .opencode/plugins/ in the repo. Assuming you allow that folder to be tracked, the tools will also be shared among collaborators.

Personal tools go in ~/.config/opencode/plugins/ for use across many projects.

Plugins Are TypeScript
OpenCode loads TypeScript and JavaScript plugins directly, but we recommend using TypeScript so that Plugin.define() has nice type information.

Now, local plugin dependencies are not installed automatically. Plugin.define() needs to have @opencode/plugin listed in a package.json, for example:

mkdir -p .opencode
cd .opencode
bun add @opencode/plugin@2.0.3

With that dependency available, you create a plugin file and register the tool with ctx.tool.transform(). For example:

import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "applymaxxing.database-tool",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "database",
        description: "Query the project database",
        input: {
          type: "object",
          properties: {
            query: { type: "string" },
          },
          required: ["query"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { query } = input as { query: string };
          return { content: `Executed query: ${query}` };
        },
      });
    });
  },
});

If that file lives at .opencode/plugins/database.ts, OpenCode discovers the plugin automatically and registers the database tool. The id names the plugin, and the name of the tool is what OpenCode exposes to the model.

Tool Definitions
Each tool needs a name, description, JSON-compatible input schema, and execute function. It can also declare an output schema. If you omit that schema, you'll need to return model-visible content (plain text) as the example does.

The optional second argument to execute contains session metadata like sessionID, agent, and messageID, plus a progress function for reporting status.

By default, custom tools use Code Mode, meaning the model writes JavaScript that calls tools, and OpenCode runs it through the execute tool. This lets the model combine tool calls and process their results in code.

That said, this example sets options: { codemode: false } so the model will call database directly, just to show that you can.

Tool names are normalized, so duplicate names can collide. Give your tool a specific name instead of trying to replace a built-in... unless you really want to override one.

Assignment
Give OpenCode a tool for running SlopLang programs.

Install Bun, the JavaScript/TypeScript runtime and package manager, if you don't already have it (or tell your agent to). On Linux, you may need to install unzip first.

curl -fsSL https://bun.com/install | bash

Exit OpenCode and reopen it from the project root in a new terminal. Confirm bun --version works.

Create the .opencode directory in the project root.

Tell OpenCode to install @opencode/plugin@2.0.3 in .opencode/ with bun. Also have it add node_modules/ to the project's .gitignore so installed dependencies stay out of version control.

Tell OpenCode to create a plugin, .opencode/plugins/run-slop.ts, using the example above for structure:

The plugin should define a run_slop tool, which accepts a file path and runs it with Sloperator, returning stdout, stderr, and exitCode as JSON output.

Ensure codemode is set to false so the agent calls the tool directly.

Have the tool run Sloperator with uv run --no-active from the project root, to avoid issues with the virtual environment path.

Tell OpenCode to use the new run_slop tool on examples/hello.slop. If the tool isn't available, you may need to use the /reload command or restart OpenCode. Confirm that it calls the tool and reports hello, slop.

Tell OpenCode to run and submit the CLI tests from the project root.

### L6: Tool Permissions
OpenCode lets you decide whether a tool action should run automatically, ask first, or simply be denied using the permissions array in opencode.jsonc:

{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "shell", "resource": "*", "effect": "ask" },
    { "action": "edit", "resource": "*", "effect": "allow" },
    { "action": "webfetch", "resource": "*", "effect": "deny" },
  ],
}

Each rule's effect is one of:

allow: run without approval

ask: prompt before running

deny: block the action

Each rule matches an action and a resource. A resource can be a path, command, URL, search query, skill ID, or subagent ID. Both fields support wildcards.

For example, this changes the default behavior for both webfetch and websearch to ask:

{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [{ "action": "web*", "resource": "*", "effect": "ask" }],
}

Rules are evaluated in order, and the last matching rule wins, so put broad defaults first and narrow exceptions later.

Default Behavior
OpenCode starts fairly permissive for most tools:

Most permissions default to allow

external_directory (accessing directories outside where OpenCode was started) defaults to allow

read is allowed by default, but .env files default to ask

One permission action can cover several related tools:

edit controls the edit, write, and patch tools.

shell controls shell commands.

subagent controls which child agents may run.

Assignment
Configure which tools OpenCode can use without asking.

Tell OpenCode to update opencode.jsonc so run_slop and bootdev run commands are allowed, while other shell commands require approval. Put these rules at the end, with the broad shell rule before the bootdev exception.

Allowing a custom tool like run_slop also allows whatever code it runs internally. Requiring approval for shell will not stop run_slop from executing commands.

Tell the agent to run uv run pytest -q. Approve just this request when prompted.

Tell it to run examples/hello.slop with run_slop. Confirm that it runs without asking.

Tell OpenCode to run and submit the CLI tests from the project root.

The agent may sometimes call a different tool than the one you expected, so when testing permissions be sure to watch the tool calls and steer it back to the intended path if needed.

### L7: Sandboxing
If you've ever thought,

Gee, maybe it isn't smart to allow a stochastic parrot to access all the data on my machine and execute arbitrary code...

rest assured, you're not crazy. That's where sandboxing comes in. You run OpenCode, or something even more autonomous like OpenClaw, in an isolated environment with limited access to your files, credentials, and network.

Then, if it does something dumb, you've at least limited the blast radius. The degree of protection depends on how heavily you locked down the environment.

When Should You Sandbox?
Sandboxing is especially useful when you're running unfamiliar code or dependency install scripts, working near sensitive data, or letting an agent run more autonomously with fewer approval prompts.

For a familiar project, you may choose to work directly on your dev machine and review any dangerous tool requests. But approving a command does not isolate the code it runs, and careful prompts don't guarantee safe behavior.

How to Sandbox
There are about as many ways to sandbox as there are to skin a cat.

You can buy a separate machine and run OpenCode there.

You can run OpenCode in a dedicated virtual machine locally or in the cloud.

You can run OpenCode in a Docker container or Docker Sandbox with access only to the project files it needs.

There isn't a right answer, but be deliberate about what you share with the model! A container can still change a host folder that you mount with write access. Credentials and network access can also let code inside the sandbox affect systems outside it.

One benefit of sandboxing that may surprise you is productivity. In a disposable environment with limited access, you can be much more permissive with your agent and let it run for longer without needing to babysit it the whole time.

#### Quiz Explained
Both answers come from the same idea: the safest setup is the one with the fewest paths from the untrusted code to things you care about.

Question 1: Why a disposable VM?

The install scripts are unfamiliar code that can run anything. A disposable VM with no access to your personal files or credentials limits the damage in two ways:

Isolation: The VM has its own operating system, so the script can't reach your home directory, SSH keys, or saved tokens.

Disposability: If something goes wrong, you delete the VM and start over. Nothing important is lost.

The other choices fall short:

Your terminal, but tell the agent to be careful: Instructions don't enforce anything. The script runs with your permissions.

Create a separate profile: A profile usually separates settings, not the operating system. The script can often still read your files and credentials.

A tmp/ directory: It's just a folder on your real machine. A script can read or write anywhere your user account can.

Question 2: Why isn't a container always safe?

A container is isolated, but it isn't a perfect wall. A bind mount with write access connects a folder on the host to a folder inside the container. If the container can write to that folder, anything it does there also changes your real files. The container is only as protective as the mounts and credentials you give it.

The other choices are wrong for different reasons:

"Of course, that's what they're made for": Containers reduce risk, but they don't guarantee safety by default.

"The AI will always escape confinement": This overstates the risk. Good isolation makes escape hard, and the real danger is usually a mount or credential you chose to share.

The main lesson is to decide what the sandbox can access before you run anything. Mount only the project files it needs, and avoid write access unless the task requires it.

## CH4: Prompting
### L1: Prompting
Ever heard the term "prompt engineering"? There were a few months in 2025 when the talking heads were saying things like:

Don't be a software engineer, be a prompt engineer.

As it turns out, being a good "prompt engineer" is just being a good software engineer that follows a few best practices when working with agents.

Click to hide video

What Doesn't Make a Good Prompt?
Unsurprisingly, shouting:

YOU ARE A 10X SENIOR ENGINEER AT META. DESIGN MY APP LIKE THE BABY OF JOHN CARMACK AND LINUS TORVALDS WOULD.

is not an effective prompting tactic.

What Makes a Good Prompt?
Be specific (you need strong technical skills to be able to do this)

Define constraints

Add meaningful context

Describe edge cases

Provide validation instructions

Your agent is exceptionally good at:

Applying code changes quickly

Spotting patterns and searching for code related to the task

Ensuring tests, linters, and formatters pass

Your agent does not:

Understand your customers or business goals inherently

Have full context of the history or future plans for the project

Have a complete understanding of any architecture that lives outside the repo

Know how the running system behaves (unless you've provided logs or other context, which is a good idea)

Care nearly as much as you do about keeping the "lines of code" count sane

Have taste

Assignment
Sloperator's \t escape is broken: it produces the letter t instead of a tab character.

See it for yourself. Create a new examples/tab.slop:

— Does the tab escape work?
hallucinate(“name\tscore”)✨

Run it:

uv run sloperator.py examples/tab.slop

You'll get nametscore, when you should get name and score with a tab between them!

Write a prompt that gets OpenCode to fix the escape. Use the checklist above:

Point it at the right code.

Constrain what it's allowed to change.

Give it a way to prove the fix worked.

Run examples/tab.slop again and confirm you get a real tab.

Tell OpenCode to run and submit the CLI tests from the project root.

### L2: Plan Agent
OpenCode ships with two built-in primary agents:

Build (default): The agent can take action on the codebase: edit files, run commands, use tools.

Plan: The agent can inspect the project, run shell commands, ask questions, and plan changes. OpenCode blocks its edit, write, and patch tool calls from modifying project files – except for dedicated plan files.

I've almost stopped using Plan agents entirely. It's a personal preference, but I just talk to the agent in Build mode, iterate on actual code changes, and eventually arrive at a final solution. The model is smart enough to know we're planning and not actually make changes yet.

If I do want an intermediary step where I create a checklist, I just stay in Build mode and have it write a Markdown file for me.

Okay, so whether you actually switch to "plan" or just plan-in-build mode is up to you, but there are still some best practices to consider:

If you're confident about what you want, force the agent to write a plan, then review it and clarify any points before it implements.

If you're not confident about what you want, force the agent to ask you clarifying questions before it proposes a plan.

Making your agent ask you questions is one of the best "productivity hacks", particularly when you're feeling blocked on a task. In my experience, agents are much better at helping you brainstorm and clarify your ideas, than they are at producing creative ideas on their own.

Assignment
Plan and add support for the loadbearing keyword, SlopLang's immutable variable declaration (like const in other languages). For example:

loadbearing LIMIT = 100✨
slop score = 10✨

— allowed
score = score + 1✨

— not allowed
LIMIT = 200✨

score can be reassigned, LIMIT can't, so that last line should be a runtime error:

cannot assign to loadbearing 'LIMIT'

Press Shift+Tab to cycle agents until Plan is selected.

Tell it to investigate adding loadbearing, and tell it to ask you questions before proposing a plan.

Use the following requirements to answer its questions:

Needs an initializer

Can shadow an outer variable in an inner block, just like slop

Should reject reassignment with the message cannot assign to loadbearing '<name>'

Cannot be redeclared in the same scope

Should be documented in docs/spec.md

Add tests

Update docs/spec.md

Give it any of the above requirements it didn't ask about before agreeing on a plan.

In the same conversation, use Shift+Tab to switch back to Build and tell it to implement the plan.

Tell OpenCode to run and submit the CLI tests from the project root.

### L3: Canceling
One of the easiest ways to make @sama a lot of money waste tokens with coding agents is to let a bad loop continue for too long.

If you're watching your agent work (and let's be frank, most of the time you actually shouldn't be), you'll see the tools it's calling, the changes it's making, and the reasoning it's producing in real time. If something looks off, press Esc twice to cancel the loop.

Just correct the bad behavior with a new prompt and try again. Canceling preserves the conversation context and doesn't undo changes already made.

After I fire off a prompt I usually tab away to work on something else (that's one of the main productivity boosts of using an agent). That said, sometimes I hang around for about 10 seconds, especially if it's a particularly large task, just to make sure things got off to a good start.

Adding a Cancel Condition
Another big-brain strat is to bake a "cancel condition" directly into your prompt. This is super useful if the start of the task is "research" and the next step is "implement". If the research comes back with less than optimal results, you want the agent to stop and ask you what to do next, rather than blindly implement a bad plan. For example:

If you can't find an API endpoint that matches the functionality we need, pause and ask me what to do next.

### L4: Steering
Now, sometimes you fire off a prompt and immediately realize you forgot to mention something important.

You could press Esc twice to cancel the run, then send a new prompt. Instead, just steer it: type the new prompt and press Enter while the agent is still running.

A steering message gets picked up at the next step boundary (usually as soon as the tool calls it's running finish). The agent then keeps going on the same task with your new information in context.

A steering message should have a grey left border to indicate the agent hasn't read it yet (unless you've changed OpenCode's theme):

OpenCode's prompt input holding the steering message do NOT push to main!, with a grey bar down its left edge marking it as not yet read.

Assignment
Steer OpenCode while it adds a syntax-check mode to Sloperator.

Tell OpenCode to add a --validate flag to Sloperator to check a file's syntax without executing it.

While it's working, send a steering message with Enter: tell OpenCode to use a --check flag instead.

Tell OpenCode to run and submit the CLI tests from the project root.

### L5: The Prompt Box
OpenCode's prompt box does more than just accept raw text. It has some nice ergonomic features that are worth knowing about.

Selecting Files
Type @ and start typing a filename. OpenCode will open a menu you can navigate with the arrow keys, then you can press Enter to attach it. For example:

Explain how functions work in @docs/spec.md

Selecting a text file has OpenCode read it into your prompt. That saves the model from having to request a read-file tool call, though large files can be truncated.

Shortcuts
Some default TUI shortcuts include:

Enter sends the prompt. While the agent is working, it sends a steering message.

Shift+Enter adds a newline. If your terminal doesn't support that combination, try Ctrl+Enter or Ctrl+J.

Up recalls an earlier prompt when the cursor is at the start of the input. Down moves forward through prompt history when the cursor is at the end.

Ctrl+C clears the input field or, if the input is already clear, exits OpenCode.

Ctrl+X, then E, opens your prompt in your external editor (VISUAL, or EDITOR if VISUAL isn't set). Save and close the editor; OpenCode reads the draft back when the editor process exits. GUI editors need a wait flag, such as code --wait.

Copy/Paste
You can paste text normally into the prompt box. By default, long pastes appear as a compact label. Don't worry, OpenCode still gets the full text.

OpenCode prompt box where a long paste appears as one compact orange-highlighted label, [Pasted ~35 lines], with Build · GPT-6.1 Sol Fast OpenAI shown beneath it.

By default, selecting text with the mouse in the TUI copies it to your clipboard. You'll see a "Copied to clipboard" toast when it succeeds.

Shell Mode
Type ! at the start of an empty prompt to enter shell mode. It runs a shell command directly, without asking the model to run it. It's useful for quick commands, not interactive terminal programs.

That said, the command and its output become part of the session, so your next prompt can refer to the result. You can use Esc to leave shell mode without running anything.

Assignment
Use TUI shortcuts to prompt the agent to create a SlopLang function.

Use @ to select docs/spec.md and examples/hello.slop so your agent has context about SlopLang.

Ask OpenCode to create examples/doubling.slop:

It should include a double function that multiplies numbers by 2 and returns the result.

Use the new function to double 13, and then print the result.

Practice using Shift+Enter or Ctrl+J to add some newlines between the task and its expected output.

In an empty prompt box, type ! and run uv run sloperator.py examples/doubling.slop in shell mode. Confirm that it prints 26.

As practice, use Up to find the prompt you sent in step 2 (you may need to press it more than once). Inspect it, then clear it without sending it again.

Tell OpenCode to run and submit the CLI tests from the project root.

Tip
The new file should contain SlopLang code like this:

clanker double(number) {
    ship number * 2✨
}
hallucinate(double(13))✨ — prints 26

### L6: Queueing
Steering blends your message into the task the agent is already working on, but sometimes you don't want that.

Say the agent is fixing a bug and you want the formatter run when it's done. Not a correction, but a follow-up. That's what queueing is for.

To queue a prompt, type it in, then press Ctrl+X before Enter to send it. The agent will finish its entire current task, then pick up the queued prompt and start working on that.

Steer: changes the work in flight (default)

Queue: waits until the current work is done, then sends the next prompt (Ctrl+X before Enter)

A queued message should be clearly indicated with the word "queued":

Screenshot of OpenCode's prompt box showing a queued prompt line that reads '1 queued' and then 'What is the airspeed velocity of an unladen swallow?'.

Assignment
Queue a follow-up while OpenCode fixes Sloperator's division-by-zero error. This SlopLang code:

hallucinate(1 / 0)✨

It should produce a nice SlopLang runtime error message, not a Python traceback.

Tell the model to fix the Python traceback from hallucinate(1 / 0)✨. It should report a SlopLang runtime error saying division by zero. Be sure it adds a test for this case.

While it's working, type another prompt: "Then run the error message tests and Ruff formatter." Press Ctrl+X, then Enter, to queue it.

Watch the follow-up get handled after the fix instead of during it.

Tell OpenCode to run and submit the CLI tests from the project root.

### L7: Prompt Examples
Prompting isn't a dark art. I'd take a technical domain expert who understands their customer over someone with a "Prompting for Dummies" cheatsheet any day.

It's easy to learn to write better prompts. It's hard to learn to code and understand your customers' needs. That said, there are some basic rules to be aware of. Some providers even have guides on writing better prompts:

OpenAI's Prompt Guidance

Anthropic's Prompt Best Practices

Google's Prompt Design Strategies

But you're here for our opinions, so here are a few more examples of good and bad prompts.

The following examples are of a software developer using AI to write code for a hypothetical online shopping site, like Amazon.com.

Clarify Scope
Worse:

Customer reviews aren't displaying large enough to be easily read; increase the font size.

Better:

Customer reviews on the product checkout page are hard to read; increase the font size of those reviews only.

Without a clear understanding of where and how much to update, the agent may choose to update a single file, or every related function across the codebase.

Provide Implementation Constraints
Worse:

Customer reviews on the product checkout page are hard to read; increase the font size of those reviews only.

Better:

Customer reviews on the product checkout page are hard to read; increase the font size of those reviews only. If the function is shared, allow configurable font size via parameters.

AI agents will often over-abstract or under-abstract aggressively, either by creating parameters that are never actually used, or on the contrary, reconstructing entirely new implementations that could have just been a new parameter.

AI can't produce good code without you.

Point the AI to Existing Patterns
Worse:

The checkout page currently always shows the price in US dollars. It should localize the price to the user's currency.

Better:

The checkout page currently always shows the price in US dollars. It should localize the price to the user's currency. Take a look at the gift-code page, which already implements this pattern.

The model REALLY wants to solve the problem, and it won't always scan your entire codebase perfectly to find existing patterns, especially if they're not easily found via a keyword-based regex. Tell it where to look if you already know the place.

Break Massive Tasks Into Smaller Steps
Worse:

Build me a new checkout experience from scratch using Stripe.

Better:

Build a new checkout page component on the frontend, using mock data for now.

Then work with the agent to get the UI the way you want it...

Add the backend endpoints necessary for the checkout page to function, and update the frontend accordingly to use them.

Then work with the agent to hook up the backend logic...

This one depends on how much planning you've done. If you wrote a detailed architecture prompt or had a long Plan session already, you can try to one-shot bigger tasks. It's higher-risk, higher-reward. If you step away and let the model cook, there's a good chance it goes off the rails early in a way that was entirely preventable.

#### Interview with Boots
Boots
Your shopping site has a "customers also bought" carousel on the product page. It's slow because it fetches every product in the category, and the cart page already solved this exact problem with a paginated endpoint.
A teammate, Allan, handed their agent this prompt, to lackluster results:

carousel is slow fix it now you dingus

Rewrite the prompt into something you'd use, and explain what you changed and why.

#### Interview expected solution by Boots 
Boots is expecting you to satisfy the acceptance criteria:

Accept if the rewritten prompt hits at least two of these, or provides a clear alternative that's still
an obvious improvement:

- **Scope:** the carousel on the product page, not site-wide performance.
- **Existing pattern:** reuse the cart page's paginated endpoint instead of inventing a new approach.
- **Constraint:** a limit on how far the change can reach, like leaving the shared data layer alone.
- **Validation:** a way to confirm it worked, like a test or a before-and-after measurement.

If it hits fewer than two, don't reject it outright. Nudge the student toward what's missing
and let them try again. Only reject if they ignore the best practices from this lesson entirely.

### L8: Speech to Text
Often, you already have the context your agent needs in your head, but typing it out is a huge pain in the butt.

Using speech-to-text (STT) to do brain dumps is probably the highest-impact/lowest-effort improvement you can make to your prompting.

Agents Summarize Well
You don't need to polish a spoken prompt as you would a PR description meant for a human. Agents have no problem understanding messy wording and corrections like "Um, actually, forget that, do this other thing," but what helps is the extra context you provide, not the additional words themselves.

A typed prompt might look like this:

Fix the checkout bug where discounts don't apply correctly.

Whereas a spoken prompt will look more like this:

Fix the checkout bug where discounts don't apply correctly. I think it only happens when the user has both a promo code and store credit. The old checkout flow handled this in applyCredits, but the new flow moved discount logic into the payment step. Please compare those paths before changing anything, and don't rewrite the whole checkout pipeline unless you find a real reason. Oh, and I think Dan made a PR about this 5 or 6 days ago; you can probably find that commit on the main branch.

That second prompt is messier, but it's much more useful to an agent.

For agent prompts, voice should be your default input method.

Which Tool to Use?
Some agent harnesses have STT built in, but honestly, we prefer to use a dedicated tool that will work the same way across your entire machine. After all, you might want to use it for tasks other than prompting in OpenCode.

Handy is a good default speech-to-text tool that works on Linux, macOS, and Windows. I've configured it so that:

I move my cursor into the text input I'm working with (like OpenCode's prompt field).

On my Mac, I hold down Ctrl+Alt+Cmd to start recording (it's a psychotic key combo, I know... but hey, it doesn't conflict with anything).

I speak my prompt.

I release Ctrl+Alt+Cmd, and the words are ~instantly pasted into the focused text input (it's wild how fast it is).

Hex is another solid option for Apple silicon, with Windows and Linux builds in beta.

My favorite thing about these speech-to-text tools is that they use local models. The recordings of your voice never leave your machine.

Assignment
Use your voice to give OpenCode a real task.

Set up Handy or another dictation tool if you don't already have one.

Dictate a prompt telling OpenCode to create a new examples/countdown.slop file. It should contain SlopLang code that prints 3, 2, and 1 on separate lines, then prints liftoff. Review the transcription before sending it.

Have OpenCode run the new example code and check its output.

Tell OpenCode to run and submit the CLI tests from the project root.

## CH5: Agents
### L1: Agents
Agents in OpenCode are configurable AI assistants with their own prompts, models, and permissions.

OpenCode ships with two built-in primary agents, "Build" and "Plan", but you can also create your own with custom tools, model settings, instructions, etc.

For example, you might want a review agent that:

Can read files and diffs, but can't edit

Can't run any destructive shell commands

Is pre-loaded with instructions to compare each change against a set of rules

Won't ever run more than 6 agentic cycles without human input

I know, the word "agent" is an incredibly overloaded term... OpenCode itself is called a "coding agent," but then these configurable assistants within it are also called "agents."

And OpenClaw, for example, is a very different take on agents. Sorry, that's just the way it is. Try to keep up.

#### Quiz Explained
Let's break down both questions and look at why those answers are correct:

Question 1: What does a custom agent define?
Answer: Instructions, model preferences, and permissions for a particular job

An agent in tools like OpenCode isn't a new machine learning model from scratch, nor does creating one involve fine-tuning or retraining weights. Instead, an agent is a specialized configuration wrapped around existing models.

As shown in the lesson's review agent example, a custom agent configures:

Instructions (Prompts): What role it plays and rules it should follow (e.g., comparing changes against a specific set of rules).

Model preferences: Which LLM to call for that specific workload.

Permissions & Tools: What it is allowed to do or see (e.g., can read files and diffs, but cannot edit files or run destructive shell commands).

Question 2: Most coding tasks require a specialized agent.
Answer: No, the default agent works for most things.

Primary built-in agents (like OpenCode's "Build" agent) come equipped with general-purpose tools to read, write, edit, and run code. For the vast majority of day-to-day coding tasks—such as implementing a function, debugging an error, or writing tests—the general assistant handles the job well without special constraints.

Specialized agents are generally reserved for specific workflows where you want tightly constrained behavior, such as a read-only code reviewer or a planning agent that shouldn't touch files directly.

### L2: Temperature
Prompting matters, but model settings can matter too. If your agent acts too chaotic, too verbose, or too eager to wander off into weird ideas, the prompt itself might not be the problem.

Nearly all LLM providers support settings that control the model's behavior outside the prompt itself. One of the most common is "temperature."

Lower temperature (closer to 0.0) means:

More focused responses

Less randomness

Higher temperature (closer to 1.0) means:

More variety and "creativity" (scare quotes intended)

Less control over the output

There are some developers who get really deep into knob-turning, which is why we expose these config options for them. But personally I don't really mess with temperature at all when coding.

Don't Overtune
I know you think you've graduated from "Software Engineer" to "AI Engineer," but spending hours tweaking temperature is not time well spent, especially when the next model update might completely change your favorite settings.

So, use the defaults unless you have a clear problem that's best addressed by changing temperature.

Set temperature on the provider, model, or variant. DeepSeek ignores temperature in thinking mode, so this model-level override for DeepSeek V4.1 Flash Free also disables thinking:

{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "opencode": {
      "models": {
        "deepseek-v4.1-flash-free": {
          "body": {
            "reasoning_effort": "none",
            "temperature": 0.1,
          },
        },
      },
    },
  },
}

These request fields depend on the provider, not every provider supports every setting.

Assignment
Compare Sloperator slogans at two temperatures.

If your normal preferred model does not allow temperature configuration, use one that does (like opencode/deepseek-v4.1-flash-free) instead.

Tell OpenCode to update the model field in opencode.jsonc if needed; that needs to be set to a model that supports temperature.

Tell OpenCode to set your model's model-level body.temperature to 0.9 in opencode.jsonc, using the example above.

If you're using DeepSeek, also set body.reasoning_effort to "none" for this exercise.

Start a new OpenCode session, then ask the model to brainstorm five Sloperator slogans, and save them in SLOGANS.md.

Have the agent lower the model's temperature value to 0.1.

Start yet another session, then ask for five more slogans, and save them in SLOGANS.md as well. Compare the responses.

Tell OpenCode to run and submit the CLI tests from the project root.

After submitting, go back to your preferred model and default temperature. Also remove the body.reasoning_effort override, if you added it.

### L3: Custom Agents
A custom agent can be defined easily with a Markdown file. And OpenCode watches for changes in its config directories, so if you update an agent's settings, it will normally reload without a restart.

Put the file in one of these locations:

.opencode/agents/ for a project-specific agent

~/.config/opencode/agents/ for a global agent

For example, a file at .opencode/agents/review.md creates a review agent in the current project:

---
description: Reviews code for bugs, regressions, and risky changes
mode: primary
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: deny
---

You are a code review agent. Focus on:

- Finding bugs and edge cases
- Explaining tradeoffs clearly
- Suggesting changes without making direct edits
- Code quality and best practices
- Performance implications
- Security concerns

There are two parts to the file:

The frontmatter at the top configures the agent.

The Markdown body below that is the agent's system prompt.

The frontmatter fields in this example are:

description: tells OpenCode and the model when this agent should be used

mode: whether it's a primary, subagent, or all agent (we'll talk about subagents soon)

permissions: controls what the agent can do and which resources it can act on

Create a custom primary agent when you need separate permissions, tools, or subagent access. A custom agent is overkill when all you need is a different system prompt.

Assignment
Create a read-only agent for reviewing Sloperator.

In Build mode, tell OpenCode to create .opencode/agents/review.md as a new primary agent. Give it code-review instructions and permissions that deny all actions except read, glob, and grep using the format shown above.

Use Shift+Tab to switch to the review agent and tell it to review the division implementation and tests. Read its findings.

If the new agent doesn't appear, use the /reload command to reload your configuration without restarting OpenCode.

Switch back to Build.

Tell OpenCode to run and submit the CLI tests from the project root.

### L4: Max Steps
Sometimes you know a task really just shouldn't take that long.

You can limit your agent's ability to spin its wheels with the steps setting. Each step is one model response, which can include multiple tool calls. The results of those calls feed into the next step.

If you set steps: 5, the agent gets at most five model steps. On the final step, OpenCode disables tool calls and asks the model to summarize. A new user prompt will reset the allowance.

{
  "$schema": "https://opencode.ai/config.json",
  "agents": {
    "quick-thinker": {
      "description": "Fast reasoning with limited iterations",
      "system": "Solve problems with minimal steps.",
      "steps": 5,
    },
  },
}

Agents can be specified in either Markdown or JSON.

Frankly, you probably won't use this setting very often in day-to-day coding, but it can be very useful when you're building an automated pipeline that uses an agent, with something like opencode run.

Assignment
Limit the review agent's steps in one run.

In Build mode, tell OpenCode to set steps: 2 in .opencode/agents/review.md.

Select review and tell it to inspect the lexer, parser, and evaluator in separate tool calls before reviewing their error handling. Watch how far it gets before summarizing.

Some models don't always work with OpenCode's max steps configuration. If that's the case, you'll have to try switching to a different model.

Switch back to Build.

Tell OpenCode to run and submit the CLI tests from the project root.

### L5: Subagents
Subagents are specialized agents that your primary agent can spin off concurrently to tackle narrower jobs. OpenCode ships with two built-in subagents:

general: a general-purpose worker that can research and execute multi-step tasks

explore: a fast, read-only worker for codebase and web exploration

Why Bother?
The big advantage is isolation.

When a primary agent invokes a subagent, that work happens in a child session instead of cluttering the context of the parent session with every search, command, and intermediate thought.

Subagents can also be cost-efficient because the isolated session can use a different model. For example, you might want your explore subagent to use a small, cheap model for searching around the codebase, then summarize its findings and inject them back into the parent session for your expensive model to analyze.

They can also be faster because subagents can run in parallel. When it launches a subagent in the background, your primary agent can keep working and receive the result when it's ready. Foreground calls wait for the subagent to finish.

How to Use Subagents
Subagents are mostly called autonomously by your primary agent, just like any other tool. However, you can also invoke them manually with the @ symbol:

@explore go find all the files related to authentication and summarize their contents for me

I never call subagents explicitly (though my primary agent uses them invisibly, of course). Your mileage may vary.

Assignment
Have a subagent find a gap in Sloperator's lexer test coverage.

Tell the primary Build agent to delegate a search to explore for a LexicalError missing a regression test.

Inspect the child session's work and its summary. (You can click the subagent's name in the session to see its work. It's collapsed by default.)

Tell the primary Build agent to create tests/test_lexer_regression.py and add a test for the untested error.

Tell OpenCode to run and submit the CLI tests from the project root.

Tip
The missing test is for tokenizing @. The lexer already raises LexicalError with the message unexpected character '@'.

### L6: Task Permissions
Just because a subagent exists doesn't mean every agent should be allowed to invoke it.

You can control that with subagent permission rules.

{
  "$schema": "https://opencode.ai/config.json",
  "agents": {
    "orchestrator": {
      "mode": "primary",
      "permissions": [
        { "action": "subagent", "resource": "*", "effect": "deny" },
        {
          "action": "subagent",
          "resource": "orchestrator-*",
          "effect": "allow",
        },
        { "action": "subagent", "resource": "code-reviewer", "effect": "ask" },
      ],
    },
  },
}

These rules give the orchestrator agent the following behavior:

* denies all subagent invocation by default

orchestrator-* allows any subagent ID that starts with orchestrator-

code-reviewer requires approval before the orchestrator can invoke that subagent

The exceptions work because OpenCode evaluates rules in order and the last matching rule wins.

These rules only restrict what an agent can invoke automatically. They do not stop you from manually invoking a subagent directly through the UI.

Assignment
Block automatic delegation to explore.

Tell OpenCode to append a project permission rule denying the explore resource for all subagents.

Tell the primary Build agent to delegate a lexer search to explore, rather than invoking it yourself with @explore. Confirm that it cannot launch the child agent.

Tell OpenCode to run and submit the CLI tests from the project root.

## CH6: Context
### L1: What Is Context?
Context is all the information your AI model can "see" when it's generating a response. A "context window" is the limit on how much of that information the model can work with at once.

Click to hide video

Giving an agent the ability to read files, connect to a database, or call an API does not automatically put that data in the model's context. The agent needs to fetch it first. When the model is generating text, it uses the tokens in context to predict the next token, then repeats the process with the new token included.

AI inference pipeline. Input tokens, also called context, prompt, or request, enter the AI Model carrying 'what is 4 + 2', and the model emits output tokens, also called completion, generation, or response, reading 'no problem! the answer is 6'.

What makes AI feel more sophisticated is that all the tool-calling, file-reading, etc. injects more information into context – often managed automatically by agents – before the model generates its final response to a prompt.

Why Not Just Say "Prompt"?
The prompt that you enter is only part of the context, and with coding, usually a very small part. Context can include:

System prompts

Previous messages

Reasoning tokens

Tool calls and their results

Your prompt (latest user message)

A context window of 1 million tokens can hold roughly 750,000 words of English text, or about 1.5x the length of the entire Lord of the Rings trilogy. That's much more than you'd ever write into a prompt by hand, but not so much when you're trying to shove your entire codebase, documentation, and session history into the model's context.

### Quiz Explained
Let's break down both questions to see why these are the answers!

Question 1: Which is NOT automatically part of a model's context?
Answer: One of your personal GitHub repos

Why:
Context is strictly the data currently provided directly to the model in the request tokens—what it can "see" right at this moment.

Your latest prompt is always part of the context, because that's the message sent to the model to trigger a response.

A tool result sent back to the model becomes part of the context once an agent or system runs a tool and injects the output back into the conversation history.

Your personal GitHub repo, however, sits on GitHub's servers. Even if an agent has permission or access to fetch from GitHub, the code does not magically exist inside the model's context window until something explicitly reads it and sends the text into the context.

Question 2: A model starts with your entire codebase in its context if it has read permission.
Answer: False

Why:
Permission is not the same as presence.

Having "read permission" just means the agent is authorized to inspect files when requested. If every file in your entire codebase were automatically loaded into context from the start:

You would quickly blow past the model's context window limits on any reasonably sized project.

It would cost a massive amount in tokens and latency for every single prompt.

Instead, an agent only reads and pulls specific files into context when instructed or when a tool fetches them.

### L2: Context As RAM
Just like RAM is the working memory of a computer, it's useful to think of a model's context window as its memory.

You wouldn't slow your computer down by hoarding tabs, would you? Then why bloat your context window?

Or if you are a tab-hoarder like me, hopefully you at least understand it's not ideal.

Managing Context in OpenCode
The "Context" section in OpenCode's right-hand sidebar shows your current context usage in tokens and as a percentage of your model's maximum.

When your agent goes about reading files, fetching data from the web, or using tools, it's storing all that data (or sometimes a summary of it) in the context window. Remember how we talked about how each token prediction is a simple pipeline?

input tokens -> model -> next token

Well, if your input is full of irrelevant information, not only will it make your inference slower and more expensive, it can also confuse the AI and make it more likely to generate a bad response.

Agents are pretty good at figuring out what files to load, what folders to look in, etc. Just make sure your prompt has as much relevant info as possible.

When you're explaining a task to a coworker, you don't bring in the story of your latest failed romantic endeavor (I hope). You just give them the details needed for the task at hand. That's also how you should treat your LLM's context.

Assignment
There's a comment-line counting bug in sloperator/lexer/scanner.py!

Tell OpenCode to fix the bug in sloperator/lexer/scanner.py.

— a comment
@

This "code" should report a lexical error on line 2, but the lexer reports it on line 1:

Tell OpenCode to add a regression test for the bug in tests/test_lexer.py.

Then tell OpenCode to run and submit the CLI tests from the project root.

### L3: New Sessions
So managing context is super important, and luckily, you don't have to manually do much to keep your context sane.

90% of the time, all you need to do is kill it with fire start a new session. When your current session's context is getting too large, or more importantly, you're noticing that the model is referring back to old irrelevant instructions, assumptions, or data – just start fresh.

The /new command in OpenCode starts a fresh conversation without carrying over the previous session's history. Project instructions still apply, and your files stay as they are.

Don't worry, you can use the /sessions command to jump back and resume any previous session at any time. Or use the tabs along the top of the TUI.

Personally, I don't love the tabs, because I use tabs within my terminal. If you want, you can disable them in /settings.

Assignment
Start a new session to extend SlopLang's hallucinate() (print function).

Use /new to open a new session.

Tell OpenCode to allow hallucinate to accept any number of arguments, print them separated by spaces, and end with a newline. With no arguments, it should print a blank line. Have it update the tests and docs/spec.md.

Tell OpenCode to run and submit the CLI tests from the project root.

### L4: Token Economics
Bloated context doesn't just cause problems for your model's performance, it can also hurt the ol' pocketbook. As we discussed earlier, AI usage is generally billed by the token (or by a subscription with token caps).

But generally speaking, more tokens mean more cost. And larger context = more input tokens.

Accumulation
How is it even possible to use millions of tokens?!? Well, each agentic step can add tool calls and reasoning steps that you don't even see. So a few prompts can easily balloon into many tens of thousands of tokens underneath your conversation.

Also consider that each time you send a message, the LLM has to reprocess the entire conversation. It doesn't only process the new message like a human would. If your session already has 100,000 tokens in context, sending 10 more messages in that conversation means at least 1 million input tokens, even if no other tool calls are made.


Diagram unavailable: Three requests to the model. Request 1 sends Message 1 and gets Reply 1. Request 2 resends Message 1 and Reply 1 along with Message 2. Request 3 resends all four earlier messages along with Message 3.

Caching
To be fair, input tokens usually cost far less than output tokens. And a significant percentage of input tokens get cached, which further reduces the cost.

Cache hits are not guaranteed, though, and cached tokens still occupy context space and cost money. For example, Google's input pricing for gemini-4-carbon includes a 95% discount for cached tokens:

$4.00 per million uncached input tokens

$0.20 per million cached input tokens

Sadly, caches can expire. For example, Claude's default prompt cache lasts five minutes, and the timer resets with each use. A busy agent will keep the cache warm, but if you stop to review a diff for too long, your next message may have to pay to cache the entire conversation again.

It's not worth rushing your code reviews to save a few cents, but if you're coming back from a break to start something unrelated, it's a reason to consider starting a new session.

Don't Shove Everything in Context
Not every session you start needs to have the entirety of your codebase, docs, and session history in context. That's why agent harnesses like OpenCode have tools for fetching files and data on demand. You can keep prompt templates, documentation, and instructions for tool calling elsewhere (like in files on disk) and tell your model to go read them as needed.

#### Quiz Explained
Let's break down each of the questions and why those answers are correct:

Question 1: Does prompt caching make context free?
Answer: No, cached input tokens are cheaper, but still cost money and occupy the context window.

Why:
Prompt caching is an optimization where the provider saves the processed state of previously seen tokens so it doesn't have to compute them from scratch.

While providers offer massive discounts on cached tokens (often 80% to 95% cheaper), they still charge a small rate for reading from that cache (for instance, $0.20 per million instead of $4.00 per million).

Furthermore, cached tokens still physically reside within the conversation history, meaning they still take up space against the model's total context limit.

Question 2: Cached input tokens cost $0.30 per million. How much would 12 million cost?
Answer: $3.60

Why:
This is straightforward arithmetic:

Rate: $0.30 per 1,000,000 tokens

Total tokens: 12,000,000 (which is 12 blocks of 1 million tokens)

Calculation: 12 * $0.30 = $3.60

Question 3: My prompt was pretty small, but it's using a lot more tokens than I expected. What else can increase the number of tokens used?
Answer: Agent reasoning and tool use.

Why:
When working with an AI coding agent, your visible message is only a fraction of what actually gets sent to and generated by the model:

System instructions and tools: The agent's harness automatically injects instructions and schemas for every tool available.

Hidden tool calls & outputs: If an agent decides to inspect files, run tests, or execute terminal commands, the full contents of those files or command outputs are inserted into the context.

Reasoning loops: If the model thinks through multiple steps before answering, those intermediate reasoning tokens and repeated conversation turns re-feed into the context window with every iteration.

Files on your disk that the agent hasn't read do not enter context, your editor choice has no effect on token usage, and waiting time affects latency rather than token counts.

### L5: Ignoring Files
A great way to bloat context is to let OpenCode read giant chunks of noisy, irrelevant files.

Gitignore
OpenCode's content searches use ripgrep, which respects .gitignore patterns by default. This keeps ordinary searches from getting blasted by node_modules/ or dist/ folders. That said, explicit file patterns can override those exclusions, and the agent can still read ignored files directly if needed.

You don't really need anything AI-specific here. Just make sure you actually .gitignore generated files and dependencies like you normally would:

Build output (dist/, build/, generated assets)

Dependency trees (node_modules/, .venv/)

Large logs and temporary dumps

Binary blobs that won't help code reasoning

Ignore
You might want OpenCode searches to include a path covered by .gitignore, or to exclude a path without changing which files Git tracks. To override ripgrep's default search behavior, create a .ignore file in your project root:

!dist/
fixtures/xl-dump.json

The ! pattern re-includes dist/ in search results, while the regular pattern excludes fixtures/xl-dump.json.

Assignment
Tell OpenCode to add the Sloperator playground's logs/ directory to .gitignore and uv.lock to .ignore (so Git can still track it).

Then tell OpenCode to run and submit the CLI tests from the project root.

### L6: File Watcher
OpenCode watches the filesystem for relevant changes, and those events let it reload watched skills and plugins while it's still running.

File-watching cannot merge conflicting edits. OpenCode's edit tools use the current file contents and may fail when the text they expected has changed. Review the diff whenever you and an agent edit the same file.

The watcher.ignore option in opencode.jsonc suppresses filesystem events for matching files and folders. This can reduce noise from frequently rebuilt artifacts; it doesn't stop the agent from searching or reading them:

{
  "watcher": {
    "ignore": ["node_modules/**", "dist/**", ".git/**"],
  },
}

I don't recommend messing with this option in most of your projects unless you're specifically running into watcher-related issues.

Assignment
Tell OpenCode to add logs/** to watcher.ignore in opencode.jsonc so that changes to playground logs don't trigger watcher events.

Then tell OpenCode to run and submit the CLI tests from the project root.

### L7: Lost in the Middle
Having a large context window doesn't mean a model uses every part of it equally well. A famous study called "Lost in the Middle" found that models tend to retrieve information better from the beginning and end of long contexts, rather than from the middle.

Funny enough, AI is kinda like a human in this regard. It's like it was trained on human data or something... Send your coworker a 3-page email, and they'll probably read the first 3 sentences and the last 3 sentences most thoroughly, skimming everything between.

What This Means for Prompt Design
The effect varies by model and task, and retrieving facts isn't the same as following instructions. Still, it's a useful reminder: don't bury the important stuff.

This does not mean that you can't have big prompts. You totally can! For longer prompts (and especially reusable prompt templates), just make sure the goal and the key constraints are as easy to find as possible. State them up front, and consider a short reminder at the end when there's a lot of supporting material in the middle.

Assignment
Tell OpenCode to shorten Sloperator's README.md to fewer than 50 lines. Have it move the uv run command and other validation commands into the first 20 lines, and have it simply reference docs/spec.md instead of duplicating the entire language specification.

Then tell OpenCode to run and submit the CLI tests from the project root.

### L8: Compaction

If you've never hit a context window limit using a "raw" AI provider's API, know that it's literally a hard stop. You just get an error saying the input is too long.

To avoid this, OpenCode (like other coding agents) will automatically compact your session as you approach the context window limit. In practice, and assuming you're using a model with a reasonably large window, you'll likely never have a "hard stop" because OpenCode's auto-compaction will keep you in safe territory.

How Compaction Works
Unlike lossless compression, compaction doesn't let you reconstruct every detail from the shortened version of the context. It's lossy: some information is concretely left out.

By default, OpenCode asks the model to summarize the session's history and current state, retaining some recent context alongside the summary. Earlier messages remain saved on disk, but the model continues the session using the shorter context. The summary might contain:

A list of relevant files and what matters about them

A summary of the goal and what's been tried so far

Constraints and decisions that should persist

Suggested next steps

Manual vs. Automatic
While compaction happens automatically as you approach the context window limit (you'll notice the TUI telling you that it's compacting), you can also trigger it manually at any time with the /compact command. Include instructions to guide the compaction.

Compaction used to suck, but now it's pretty good at retaining relevant context.

Sometimes I manually /compact after a task is "roughly done," like where I might make a Git commit. Then I continue from there in the same session.

I used to make new sessions all the time, but now I tend to have super long-running sessions with more compaction.

### Quiz Explained
Let's break down each of the questions and why those answers are correct:

Question 1: You must manually compact your session before hitting the token limit. (False)
Coding agents like OpenCode handle compaction automatically when you get close to the context window ceiling. While you can manually run /compact whenever you want (for instance, after finishing a milestone), you are not required to do so to prevent the session from crashing.

Question 2: What happens during compaction?
Correct Answer: Your context window is summarized, the summary is given to the model, and older messages are omitted from future model requests.

When compaction triggers:

OpenCode asks the LLM to generate a summary of the conversation, goals, decisions, and relevant files so far.

Older chat messages are omitted from active memory (though they still remain stored on disk).

The model receives this new summary plus recent messages as its updated starting context.

The alternate choice suggests that individual messages are summarized while keeping the exact same number of messages. That wouldn't effectively reduce message overhead or solve context bloat.

Question 3: What can be lost during compaction?
Correct Answer: Specific details can be omitted or "lost" in the summary.

Because compaction is a lossy process—relying on the model to summarize—fine-grained details (such as a specific line of code discussed ten prompts ago, exact error messages, or subtle edge-case requirements) can be left out of the summary.

It does not touch your repository's Git history or uncommitted local files; it only alters what the AI remembers in its active prompt history.

### L9: Configure Compaction

You can configure compaction settings in opencode.jsonc:

{
  "$schema": "https://opencode.ai/config.json",
  "compaction": {
    "auto": true,
    "keep": {
      "tokens": 10000,
    },
    "buffer": 20000,
  },
}

auto: whether to compact automatically near context limits. It defaults to true, and usually you want it to stay that way.

keep.tokens: the approximate number of tokens of recent context that OpenCode tries to preserve (in addition to the summary).

buffer: the safety margin below the model's limit, specified in tokens or context window percent. Increasing it can trigger compaction earlier.

Assignment
Tell OpenCode to enable automatic compaction with keep.tokens set to 10000 and buffer set to 20000 in opencode.jsonc.

Then tell OpenCode to run and submit the CLI tests from the project root.

### L10: Undo and Redo

I like to think of my session contexts more as "resources" than "conversations." They're ultimately logs of text, so it's easy to build tools for manipulating them. Just like git makes manipulating code changes super powerful, some agent session management tools can edit session context in ingenious ways.

The /undo command rolls back the last response the model gave you. If OpenCode captured a matching filesystem snapshot, it also restores the files changed by that response!

After running /undo and before submitting another prompt, you can use /redo to restore the conversation and files to the state that you just rolled back from. Otherwise, /redo won't work and your agent will say it doesn't exist. That said, submitting a new prompt makes the undo permanent, so you can no longer redo it!

OpenCode's snapshot capture requires a Git repository and is on a best-effort basis. /undo can't reverse all side effects of shell commands, e.g., changes to databases or files outside the working repo, effects on running processes, and network operations. So, it's a convenience, but not a replacement for good Git hygiene and backups.

I actually use /undo quite a bit. If I get a "bad" output, and I can tell it was just a bad prompt, a quick undo + re-prompt is a lot faster than trying to explain to the AI what went wrong and how to get back on track.

Assignment
Undo and restore a small test addition.

Unary minus should reject a boolean, so this SlopLang program should produce a runtime error (the ✅ emoji is true in SlopLang):

hallucinate(-✅)✨

While this is okay:

hallucinate(-1)✨

Tell OpenCode to create a new tests/test_unary_minus.py file with a regression test confirming that the unary minus operation rejects boolean values.

Use /undo and inspect the files to confirm that the test addition was reverted.

Before sending another prompt, use /redo.

Confirm the tests/test_unary_minus.py file is back.

Tell OpenCode to run and submit the CLI tests from the project root.

### L11: Forking

Another powerful context-manipulation command is /fork. It creates a new session with the same context as the current session – while also letting you quickly choose a "fork point" from the recent message history.

Sometimes I want to try a different approach, but I don't want to recreate all the context and history of my current session from scratch. I just fork off the latest message that has the context I actually want, and keep going in the new session.

Branch to try a risky idea.

Keep the main session clean.

Return to the main session if the experiment fails.

The fork separates the conversation, but both sessions share the same working directory. Returning to the original session does not undo file changes made in the fork... that said, you can always /fork and instruct the model to copy the files into a new worktree.

Assignment
This SlopLang program passes the result of add(1, 2) to hallucinate:

clanker add(left, right) {
    ship left + right✨
}
hallucinate(add(1, 2))✨

So it should print 3, and the parser should recognize the inner call add(1,2) as an argument to the outer call hallucinate(). But the current tests don't cover this case, so add a new parser test in a forked session.

Use /fork to branch from your current session. If you're in a brand-new session, /fork won't be available because there's nothing to fork yet.

In the fork, tell OpenCode to add a tests/test_nested_calls.py file with a new test covering a call used directly as an argument to another call.

Return to the original session with /sessions. Confirm that the fork's conversation is separate, while its test file is visible in the shared working directory.

Tell OpenCode to run and submit the CLI tests from the project root.

### L12: Secrets in Context
Anything you put in an OpenCode session can become part of the model's context. That includes pasted text, file contents, and shell output. Copying or exporting the session can spread that information further.

So yes, developer secrets (passwords, API keys, tokens, etc.) can leak into "context" in many ways, not just through committed code.

Why Are Secrets in Context Bad?
Even if your provider doesn't use your data for training, putting secrets in context still sends them to that provider. Giving a remote model access to your plain-text secrets is a BIG risk and should absolutely be avoided.

Now, if you're running a model locally on your own hardware, the risk is much lower because at least the secret isn't leaving your machine. But even then, you should be careful about what secrets you put into context: you might accidentally reuse that session later with a different model. Also, your session history gets saved on disk, so if a session includes a plain-text secret, now there's another copy of it to worry about.

The Good News
OpenCode's default permissions allow read for most files, but .env files ask for your approval by default.

The shell tool runs with your user's host permissions, so treat shell access as real terminal access, not as a filesystem sandbox.

The Bad News
Not all secrets are in .env files. You can still leak secrets by:

Pasting API keys directly into the chat

Approving a shell command that prints secret values

Letting logs dump authentication tokens into the terminal

Allowing OpenCode to run a script that accesses other parts of the filesystem

Copying or exporting a contaminated session into another system

Best Practices
Tune your permissions to deny reads of files you use for secrets, or require explicit approval. For example, this rule in opencode.jsonc blocks the read tool from opening .secrets files:

{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "read", "resource": "*.secrets", "effect": "deny" },
  ],
}

And just be careful. No single list can cover all the potential ways to leak secrets into context. If you notice a risk of leaking secrets in one of your projects, make a change to your workflow.

Assignment
Outright block OpenCode's read tool from opening the project's (fake) .env secret.

Tell OpenCode to append a permission rule denying read for *.env in opencode.jsonc.

Tell it to read .env with the read tool. Confirm that access is denied.

Tell OpenCode to run and submit the CLI tests from the project root.

## C7: Rules
### L1: AGENTS.md
It gets super tiresome to give the same instructions to your agent every time you start a new session.

The good news is you can keep your project-specific instructions in an AGENTS.md file so you don't need to copy and paste them every time!

Click to hide video

Where It Lives
OpenCode automatically looks for AGENTS.md in two places:

Project-level: OpenCode starts from your current working directory and walks up to your home directory. If your project is outside of your home directory, the search stops at the project root instead. So, if you start OpenCode in ~/project/src/ and have a ~/project/src/AGENTS.md file and another at the project root ~/project/AGENTS.md, both get loaded.

Global: at ~/.config/opencode/AGENTS.md. This is for personal defaults you want across all your projects (like "Always leave changes unstaged for my review" or "You can find examples of my writing style in ~/prose").

Project-level rules and global rules are combined, not replaced. The agent sees all of them.

Most agents (even Claude, finally) support AGENTS.md, but many also have their own agent-specific instructions files, like CLAUDE.md. Same exact idea, different filename.

Example
In true dog-fooding form, the OpenCode team uses OpenCode to build OpenCode, and the OpenCode repo is an S-tier example of how to use AGENTS.md files. Review an excerpt from their project-level AGENTS.md in the "Tip" section at the bottom of this page.

I like to write bullet-point-style rules, but then also list concrete examples of "good" and "bad" code that illustrate the rules. The more specific you can be, the better the agent will comply.

Assignment
Generate Sloperator's project instructions.

Run /init in OpenCode to create a new AGENTS.md file in the project root.

Read the resulting AGENTS.md. Tell OpenCode to correct any inaccurate commands or project details you find, then hand-edit the file to your liking.

Tell OpenCode to run and submit the CLI tests from the project root.

Tip
At the time of writing, this is a shortened excerpt from the project-level AGENTS.md in the OpenCode repo.

````md
- After changing the public Protocol or Server `HttpApi`, run `bun run generate` from `packages/client`. Do not edit generated client files directly.
- Keep runtime dependencies directed from Schema to Core and Protocol, then from Core and Protocol to Server. Client runtime code may depend on Schema and Protocol but never Core or Server; `sdk-next` composes Client, Core, and Server.
- The default branch in this repo is `v2`.
- Base all new branches and worktrees on `v2`, or `origin/v2` when the local `v2` ref is unavailable. Do not base them on `dev`.
- Local `main` ref may not exist; use `v2` or `origin/v2` for diffs.

## Branch Names

Use a short branch name of at most three words, separated by hyphens. Do not use slashes or type prefixes like `feat/` or `fix/`.

Examples: `session-recovery`, `fix-scroll-state`, `regenerate-sdk`.

## Style Guide

### General Principles

- Keep things in one function unless composable or reusable
- Avoid `try`/`catch` where possible
- Avoid using the `any` type
- Use Bun APIs when possible, like `Bun.file()`
- Rely on type inference when possible; avoid explicit type annotations or interfaces unless necessary for exports or clarity
- Prefer functional array methods (flatMap, filter, map) over for loops; use type guards on filter to maintain type inference downstream

```ts
// Good
const journal = await Bun.file(path.join(dir, "journal.json")).json();

// Bad
const journalPath = path.join(dir, "journal.json");
const journal = await Bun.file(journalPath).json();
```

## Testing

- Avoid mocks as much as possible, you shouldn't be using globalThis.\* at all unless it's the only option.
- Test actual implementation, do not duplicate logic into tests
- Tests cannot run from repo root (guard: `do-not-run-tests-from-root`); run from package directories like `packages/core`.

## Type Checking

- Always run `bun typecheck` from package directories (for example, `packages/core`), never `tsc` directly.
````

### L2: Rule Precedence
In a large project, you might store agent rules in several places:

A repo-root AGENTS.md

A nested AGENTS.md in a subdirectory for a specific package

A global ~/.config/opencode/AGENTS.md on your machine

Those rules are all combined into your agent's context window. OpenCode doesn't throw out one set of rules just because another exists.

Nested AGENTS.md Files
You can put AGENTS.md files in subdirectories within your project, and they'll be loaded dynamically when the agent reads files in that directory. Say you have a monorepo with the following rules files:

AGENTS.md               # root-level rules
packages/api/AGENTS.md  # API-specific rules
packages/web/AGENTS.md  # web-specific rules

The root AGENTS.md is always part of the initial instructions, but OpenCode only loads packages/api/AGENTS.md once the agent successfully reads a file or lists a directory inside packages/api/. It then adds those rules to the session once and keeps them for the rest of the conversation.

We have a monorepo at Boot.dev, and we use nested AGENTS.md files for our frontend, backend, and course content directories. No sense injecting a bunch of frontend-specific rules into context when a session only cares about backend code.

Assignment
Give OpenCode parser-specific instructions.

Tell it to create sloperator/parser/AGENTS.md specifying two conventions:

Use one method per grammar rule

Make syntax errors describe what token was found

Then restart your OpenCode session and have it apply the parser style rules to sloperator/parser/parser.py. Hint: it should combine factor and factor_tail into a single factor method and remove factor_tail, while preserving the parser's behavior.

Tell OpenCode to run and submit the CLI tests from the project root.

### L3: Writing an AGENTS.md
Writing a good AGENTS.md is simple, but not easy. A good rules file will differ from any "prompt template" you've seen online because every team, project, and domain is different.

Goal
The real goal of the AGENTS.md file is to save yourself from having to retype the same information into each new session. So at the end of the day, the most important criterion for deciding what goes into it is:

"What do I want to tell the agent every time I start a new session?"

So, let's go over common sections your AGENTS.md might have, and what to include in them.

Style Guide
Include code patterns that you do and don't like. As you're coding with AI, whenever you notice it writing code you don't like, fix it, but also tell it to update this section with the example. A brief explanation and an example are perfect.

- Avoid unnecessary destructuring. Use dot notation to preserve context.

```ts
// Good
obj.a;
obj.b;

// Bad
const { a, b } = obj;
```

Testing Guide
This section should include how and when to write tests, but also any instructions about how to run them, and how to set up dependencies if there are any.

- Avoid using mocks to the extent possible. Refactor functions to make business logic more easily testable without them.
- Use `go test` to run tests, but only test the specific function you're working on when iterating; our test suite is large.

Database Schema
Depending on your project's setup, it might be simple enough to point the agent at your migration files or ORM models to give it an understanding of the schema. If your schema lives outside the codebase, I'd recommend finding some way to make it easily accessible to the agent, and telling the agent how to find it here.

Project Structure
Give a very high-level overview of the repo so the agent knows where to look for things.

- `cmd/` – CLI entrypoints
- `internal/api/` – HTTP handlers
- `internal/store/` – Database layer (PostgreSQL)
- `migrations/` – SQL migration files

Be careful about being too detailed here. The agent is really good at traversing file trees, and an out-of-date summary is worse than none at all. That said, it can save "startup" time in new sessions by not forcing the agent to relearn the structure.

Git Workflow
This section may live in the project repo, but it may also be a better fit in your personal (global) ~/.config/opencode/AGENTS.md if it contains personal preferences rather than team preferences. It should explain how you want your agent to interact with Git (if at all) when making a change. For example, I use this:

- Never assume that you should stage or commit a change unless I ask you to. I like to review your changes unstaged.
- When I ask you to commit and push, push to a new feature branch (not `main`) if you aren't already on one.
- Rebase off of the `main` branch before pushing, unless I ask for something else.
- Look at the `git log` after rebasing. If there are any sloppy "wip" or "fixup" commits, squash them into the most logical commit message before pushing.
- Use short, single-sentence conventional commit messages.
- Never create a pull request without being asked to.

Tools / Scripts
We'll talk more about some alternative strategies for tools and scripts later, but if you have some that you want your agent to use on a very regular basis, it makes sense to list them here.

For example, at Boot.dev, we have a custom script that formats the Markdown files of our lessons in a specific way, and we point it out to the LLM here.

What to Leave Out
Don't duplicate what's already in your README.md or other documentation. Just tell your agent where to find those files if they're needed.

Don't be redundant; state each rule once with just one or two examples.

Don't put secrets or credentials in here (duh). This file should be committed.

Omit anything that the base model likely already knows. You don't need to re-teach it how to write Python code, for example.

Assignment
Tell OpenCode to rewrite the root AGENTS.md around four things: a brief project layout, the four validation commands, when to add regression tests, and a link to docs/spec.md for language behavior.

Tell OpenCode to run and submit the CLI tests from the project root.

### L4: AGENTS vs. README
Should you put your project info in AGENTS.md or README.md?

The answer is "both"... but please don't repeat yourself. The files can simply reference each other!

README Is for Humans
Your README.md is documentation for humans. Sometimes that's other maintainers, but sometimes it's just users! In many projects it doubles as a landing page on GitHub.

It can be long, include narrative, have badges, screenshots, installation steps, a changelog link – whatever humans want to know at a glance about the project.

An agent can read it, but you should only instruct it to read it on an as-needed basis.

AGENTS Is for Clankers
The root AGENTS.md is loaded into the system prompt at the start of every single session. Every token in it has a recurring cost, and it competes with your actual prompt for attention, so keep it tightly scoped.

Content	README	AGENTS	Other
"Always use slog, never fmt.Println"		X	
"Run tests with go test ./..."		X	
"NEVER USE .then OVER await YOU CRAZY BOT"		X	
Setup instructions for new human devs	X		
"To install this program locally..."	X		
API endpoint documentation			docs/api.md
"For this fix, leave the CLI alone"			Your prompt

#### Quiz Explained
Let's break down each question and why those answers are correct:

Question 1: Standing instruction to run tests after code changes -> AGENTS.md
AGENTS.md is meant for standing rules and project-wide instructions that an AI coding agent must follow automatically across the codebase (such as testing workflows, linting rules, or specific coding conventions).

A README.md is primarily for human developers and users to understand project setup, features, or installation.

Code comments only exist locally where specific code lives, so an agent won't see them as a universal rule before acting.

Question 2: Meticulous details for your current task -> The session prompt
The root AGENTS.md is loaded on every single session, so putting one-off or highly specific task details there wastes context tokens and clutters future, unrelated sessions.

Detailed instructions for whatever you are building right now belong directly in your session prompt (or user message), where the agent can focus on that specific objective without permanently altering the project's baseline rules.

Question 3: When does OpenCode load the project's root AGENTS.md? -> At the start of every new session
As noted in the lesson, the root AGENTS.md is automatically included into the system prompt when a new session begins.

Because it is loaded upfront every time, you don't have to explicitly tell the model to go read it, but it also means every token inside it has an ongoing context cost for each interaction.

### L5: Updating Rules
An out-of-date AGENTS.md is worse than no AGENTS.md at all.

Stale rules actively mislead the agent. For example, if your rules say "use the users table," but you renamed it to accounts, the agent might confidently write queries against a table that doesn't exist (at least, until the tests fail). Worse, it would have discovered the correct name right off the bat if you simply didn't have a bad AGENTS.md file.

Update Often
Update your AGENTS.md whenever you:

Rename or restructure important directories

Change your test/lint/build commands

Add or remove major dependencies

Establish a new convention (or retire an old one)

Notice the agent repeatedly doing something wrong

As models improve, revisit your rules and remove instructions that are no longer useful... the models are getting smarter over time and need less hand-holding.

Let the Bot Update Itself
I have a line in my personal AGENTS.md that says:

When I ask you to undo an AI-written change, and the mistake isn't obvious or already covered in AGENTS.md, suggest an AGENTS.md edit to prevent the same problem. Always ask permission before making the edit.

This helps the bot remind me to keep my rules files up to date. Quite often the suggested edit needs a bit of work, but it has at least gotten me in a better habit of documenting my preferences.

Assignment
This SlopLang code:

hallucinate(1 < 2 == ✅)✨

should print ✅ but currently just fails with an error:

SlopLang runtime error at line 1: operands of '<' must be numbers, got number and boolean

Tell OpenCode to fix the operator-precedence bug so the code prints ✅. Have it add a regression test in tests/test_comparisons.py.

Tell it to record the test command for tests/test_comparisons.py in AGENTS.md so it knows how to run future comparison tests.

Tell OpenCode to run and submit the CLI tests from the project root.

## CH8: Feedback Loops
### L1: Feedback Loops
AI agents are not completely useless better when they can get fast, accurate, and automated feedback about their work. A feedback loop is simple:

Attempt a change

Run a check

Inspect the results of the check

Repeat

Click to hide video

Humans do best with tight feedback loops as well, but it's even more important for AI because if the checks are good, the AI can get pretty dang far without needing to be babysat the whole way. Examples of "checks" include:

Unit tests (or integration and even end-to-end tests)

Formatters

Linters

Type checkers

Compilers

Great feedback loops do two things:

Catch bad changes quickly (before the agent builds on top of them)

Give the agent precise feedback about what failed so it can make a fix without guessing

Assignment
Add support for !, SlopLang's "not" operator. This code:

hallucinate(!✅, !❌, !!✅)✨

should print ❌ ✅ ✅. The ! operator flips a boolean, and using it twice flips it back. Currently, Sloperator doesn't support it. Using ! on a number or string should produce a SlopLang runtime error.

Tell OpenCode to add the behavior above, along with tests and an update to docs/spec.md.

Tell it to run the ruff formatter, and if formatting changes are needed, tell it to fix them and rerun the check.

Tell OpenCode to run and submit the CLI tests from the project root.

Agents are pretty smart at determining the next steps. My agent often does the ruff formatting without my mentioning formatting in the prompt.

### L2: Static Typing
Personally, I'm a big fan of statically typed languages. With AI coding, the value of static types becomes even more, well, valuable. Static analysis can immediately tell the model that it:

Called a function with the wrong arguments

Returned a value of the wrong type from a function

Accessed a field that doesn't exist

Broke an interface contract somewhere downstream

Most importantly, the model can learn these things quickly, before it actually runs the code. Types act as guardrails that catch the agent's mistakes the instant they happen, rather than letting bad assumptions compound across a dozen files. Which, as we all know, can cost quite a bit of time and money in this token-hungry world.

So, Lane, when can we make a Rust course? Surely that must be among the best languages for AI agents!

...soon™

Assignment
Use the type checker to help with an internal change. This SlopLang code:

hallucinate(1 + 2, ✅)✨
hallucinate()✨

prints 3 ✅, then a blank line. Sloperator calculates the arguments before passing them to hallucinate, so it receives the number 3 and the boolean ✅, not the text 1 + 2.

Currently, built-in functions receive those values in a Python list. We want them to receive a tuple instead, so they can't add, remove, or replace arguments. SlopLang's behavior should stay the same.

Tell OpenCode to change the argument type in Builtin.call from a list to a tuple.

Tell it to rerun the type checker and tests. Confirm the example still prints the same output.

Tell OpenCode to run and submit the CLI tests from the project root.

### L3: Automatic Formatting
Without a strict formatter, your agent will spend tokens worrying about indentation, trailing commas, and line length. Not only will it waste tokens, but it will also (like any human) be inconsistent.

So, just like when working with humans, always add a code formatter to your workflow and put the problem to rest. For example:

oxfmt for JavaScript/TypeScript, HTML, CSS, Markdown, and more

ruff for Python

gofmt for Go

It's just one less thing for your agent to worry about.

I prompt my agent to make formatting changes only as a last step, after all the logic changes are done. If I don't, I've found it can really slow things down.

I think the models are pretty good now at realizing that they're approaching the end of their work, and they'll call things like type checking and formatting on their own. If they don't, steer them in AGENTS.md.

Assignment
Make formatting part of OpenCode's normal workflow, then try it out by adding some new unit tests for joining strings. This SlopLang code should print what's shown in the comments:

hallucinate(“” + “slop”)✨
— slop
hallucinate(“slop” + “”)✨
— slop

hallucinate(“café” + “✨”)✨
— café✨

Notably, adding empty strings doesn't change the original string, and adding a string with an emoji works as expected.

Tell it to add a rule to AGENTS.md to run the ruff formatter after any code changes.

Tell it to add tests for the behavior above in a new tests/test_string_addition.py. Watch whether it runs the formatter without a reminder.

Tell OpenCode to run and submit the CLI tests from the project root.

### L4: Tests
Linters and type checks tell the agent whether the code is structurally valid. Tests tell it whether the code does the right thing. There are two types of tests, generally speaking:

Unit tests for fast, local correctness checks

Integration tests for realistic end-to-end behavior

If your agent keeps "fixing" one bug while creating another, that's a strong signal that your test coverage is too thin or your test loop is too slow. When the agent can run go test ./... or pytest after every change and get an immediate pass/fail, it self-corrects much more reliably.

Assignment
Catch a loop bug with a test before fixing it. This SlopLang code:

ralph ❌ {
    hallucinate(“never”)✨
}

should print nothing: the condition is false from the start, so the loop shouldn't run even once. But currently, it prints never!

Tell OpenCode to add a test in tests/test_loops.py that asserts that this program prints nothing. Have it run the test and show you the failure without fixing the bug yet.

Tell it to fix the loop's behavior in the interpreter code, then rerun the tests. Confirm the fix worked.

Tell OpenCode to run and submit the CLI tests from the project root.

### L5: AI and Test Economics
Writing tests with AI is way cheaper than writing them by hand, which changes the ol' "How many tests are enough tests" debate in an interesting way.

These days, you can be more aggressive about adding targeted tests because the cost of writing them has come down. But "cheap to write" does not mean "generate 1,000 brittle, low-quality tests."

Good tests communicate expected behavior. You still don't want redundant, brittle, or meaningless tests just because someone told you 100% test coverage is a "best practice."

That said, if there's undertested code that's been running correctly and deserves to be covered by tests, it's great to get the agent to help you increase the test coverage.

Should I Keep AI-Written Tests?
I've had people ask me:

"My agent makes a lot of new tests for each change. Should I commit them all? Or let the agent discard them after it ensures the code works?"

Some developers assume that all correct tests are keepers. But I actually have a higher standard:

If I'm confident that the current expected behavior of the code will be around long-term, I keep tests. Good tests help prevent regressions.

If the behavior is likely to change as the code is refactored, extended, or deleted, or as business logic changes, then I'll discard those tests after validating that the code works. Less code to maintain and change later.

I do this because I don't want thousands of tests for specific behavior that happens to be correct now, but that will likely get respecified later. For example:

A function that extracts email addresses from PDF files will likely always do that, and keeping tests for that saves me work later.

A function that sends a specific greeting message to new Discord users is very likely to change as the marketing team experiments with different messaging, so keeping tests for that creates more work later.


#### Interview with Boots
Boots
SlopLang should recognize 67 as a number and reject @ with a lexical error. An agent proposes these four tests for that behavior. Which would you keep, combine, or delete, and why? Assume the imports are present.
```
# 1
def test_integer_value():
    assert tokenize("67")[0].literal == 67

# 2
def test_another_integer_value():
    assert tokenize("68")[0].literal == 68

# 3
def test_invalid_character():
    with pytest.raises(LexicalError, match="unexpected character '@'"):
        tokenize("@")

# 4
def test_token_equals_itself():
    token = tokenize("67")[0]
    assert token == token
```

#### Expected answer
Keep tests 1 and 3 because they verify meaningful expected behavior. Delete test 2 because it adds little new coverage, and test 4 because comparing a token against itself does not verify its correctness.

## CH9: Skills
### L1: Skills
A "skill" is (mostly) just a reusable prompt for an agent.

Skills are simple, but they're useful enough to deserve serious attention. They sit in the sweet spot between "type the same giant prompt again" and "stuff every possible instruction into AGENTS.md forever."

Why Skills Exist
The problem with typing a new hyper-detailed prompt is the fundamental problem all AI aims to solve: we're lazy af and don't like to type.

The problem with using AGENTS.md and other documentation for all your reusable prompts is that there are a lot of prompts you'll want to reuse often, but not in literally every session.

Skills are prompts that you reuse frequently, but not in every session.

A skill is a directory with a Markdown file and optional additional assets, like scripts or other resources. The agent can load the skill automatically, or you can load it manually. For example, I have a talk-to-database skill. It tells the agent how to connect to my production database safely (and in read-only mode) so that it can answer questions about the data without having to re-explain all the steps specific to my setup each time.

Assignment
Add type checking to Sloperator's validation skill so the agent checks for type errors whenever you use it.

Tell OpenCode to read .agents/skills/validate/SKILL.md.

Tell it to add uv run ty check as the fourth check, after the tests, formatting check, and linter. Have it update the skill's description to mention type checking too.

Invoke @validate. Watch it run all four checks, then summarize the results.

Tell OpenCode to run and submit the CLI tests from the project root.

### L2: Writing Skills
Again, a skill is just a directory with a Markdown file that has YAML frontmatter at the top. Here's an example from the OpenCode maintainers:
```
---
name: pull-request
description: Finalize approved changes into a pull request by adding, committing, rebasing, squashing, and drafting a new pull request
---

## Checklist

1. Run the CI steps locally to ensure everything passes. If it doesn't, inform the developer.
2. Stage and commit the approved changes.
   1. If there are any sloppy "wip," "fixup," or "draft" commits, squash them into the previous most logical commit.
3. Rebase onto `main`.
4. Create a draft pull request:
   1. Check if an open PR already exists.
   2. If no open PR exists yet, open a new one.
   3. If a PR already exists, update the existing branch and PR.
   4. If the branch history was rewritten locally, push with `--force-with-lease` when updating the PR.
   5. Use this format for the title: `[ticket number] - [short description of the change]`
   6. Include a more detailed description in the body, preferring single sentence bullet points.
      1. If the work is related to a GH issue, link it in this format: `related to #1234`
      2. If the work fully resolves a GH issue, link it in this format: `resolves #1234`

## Rules

- NEVER push direct to `main`
- Sign off all PR bodies with "pr drafted by ai slop cannon"
```
Where Skills Live
Project-specific skills: .agents/skills/<name>/SKILL.md

Global (personal) skills: ~/.agents/skills/<name>/SKILL.md

The directory name determines the skill's ID; its frontmatter name is just a display label, so keep them the same unless you enjoy creating confusion for yourself.

We'll use .agents/skills because multiple coding agents understand it. OpenCode's native location is .opencode/skills, and it also discovers .claude/skills for compatibility reasons.

Invoking Skills
A skill at .agents/skills/pull-request/SKILL.md becomes @pull-request. Invoking it loads the skill's Markdown content into the conversation. You can also use /skills to open a searchable list of skills if you can't remember the exact name.

Assignment
Tell OpenCode to create a new create-test-program skill in the project. Given a language feature, it should read docs/spec.md, write an example in examples/, and add an exact-output test for it in tests/test_example_outputs.py.

Invoke @create-test-program and tell it to create a new examples/equality.slop that compares 1 == 1, 1 == “1”, and ✅ == 1, printing each result on its own line. Review the skill and the files it produces.

Tell OpenCode to run and submit the CLI tests from the project root.

### L3: Skills Are Tools
Skills aren't just manually invocable Markdown files. OpenCode also exposes them through the native skill tool.

Your agent has a list of available skills and their descriptions.

If a skill suits the task, the agent can choose to use it.

Then the skill's full instructions are loaded into context.

You might be thinking, "Wait, aren't skills literally just a tool that returns a hard-coded string?"

Well... mostly yes. I mean, the skill directory can contain scripts and other files related to the prompt, but it's not much more than that.

Some people think there's going to be this global database of skills that we'll all download from. I think there's mostly just two kinds of useful skills:

Skills you and your team write that are hyper-specific to your project and workflow

Skills that are published alongside a library or API so that users of those products can give their agents instructions for how to use them more effectively.

Good skills are specific, not generalized "magic prompts".

#### Quiz 
Let's break down both questions and examine why those answers are correct:

Question 1: When does a skill's full markdown body enter the session context?
Why "When the skill is loaded" is correct:

Context efficiency: LLMs have finite context windows, and every token loaded costs memory and attention. If OpenCode loaded the full Markdown text of every skill upfront just to show what's available, it would flood the context with unnecessary instructions.

The two-step tool pattern:

Initially, the model only sees high-level metadata (a list of skill names and brief descriptions).

Only when the model evaluates a task and determines that a specific skill is relevant does it invoke the skill tool.

Invoking that tool "loads" the skill, returning the full Markdown instructions into the active conversation context so the agent can follow them.

Question 2: You should copy skills from the internet - more skills = better model performance.
Why "No, create your own skills as needed and only download skills purpose-built for third-party APIs" is correct:

Quality over quantity: Adding dozens of random skills from the internet dilutes the model's focus, increases confusion about which tool/prompt to follow, and clutters the system prompt with generic rules.

Specificity matters: The best instructions are tailored to your exact repository, coding conventions, architectural decisions, and team workflows. Generic "magic prompts" rarely fit real-world project needs.

The exception for third-party tools: Official or purpose-built skills for specific libraries or APIs provide accurate syntax and usage guidelines directly from the authors, preventing the agent from hallucinating outdated patterns.

### L4: Skill Permissions
Just like tools, skill permissions can be controlled via opencode.jsonc:

{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "skill", "resource": "*", "effect": "allow" },
    { "action": "skill", "resource": "internal-*", "effect": "deny" },
    { "action": "skill", "resource": "experimental-*", "effect": "ask" },
  ],
}

The modes are the same, and wildcard rules work the same way:

allow: the skill loads immediately

ask: OpenCode asks before loading it

deny: the skill is hidden from the agent and inaccessible to it

You can also give one agent its own skill rules:

{
  "$schema": "https://opencode.ai/config.json",
  "agents": {
    "plan": {
      "permissions": [
        { "action": "skill", "resource": "*", "effect": "deny" },
        { "action": "skill", "resource": "internal-*", "effect": "allow" },
      ],
    },
  },
}

Rules are ordered, so the narrower internal-* allow wins because it comes after the wildcard deny.

Assignment
Tell OpenCode to require approval before loading the create-test-program skill.

In a new session and without using the @ prefix, tell it to use that skill to review examples/equality.slop and its test.

Approve the skill-loading request when it appears.

Tell OpenCode to run and submit the CLI tests from the project root.

### L5: Composable Skills
The best skills are small and narrow enough that they're useful for many different types of tasks.

Try to follow the time-tested Unix philosophy of "do one thing and do it well." If you have a massive skill, consider breaking it up into a few more reusable ones.

Bad:

cracked-engineer-god-mode

Better:

run-ci

connect-to-database

pr-review

To give a more concrete example, I could create a gitstuff skill that goes like this:

1. Review the current working directory for any changes, and call attention to any issues.
2. If there are no issues, stage the changes.
3. Commit the changes with a conventional commit message, no more than one sentence long.
4. Rebase onto `main`, resolve any conflicts, and squash all my commits into one.
5. Push to a new feature branch in the format `myname_three_word_description`.
6. Create a draft pull request with the same name as the branch, and a body that includes a bullet point list of the changes, and any relevant issue links.
7. Sign off the PR body with `pr drafted by ai slop cannon`.
8. Request a review from Allan (he has nothing better to do).

Or I could break this up into a few smaller skills:

review – Reviews the current working directory for any changes, and calls attention to any issues

commit – Stages and commits changes with a conventional commit message, no more than one sentence long

sync – Rebases the current branch onto main, resolves conflicts, and squashes

publish – Pushes to the feature branch and creates a PR for Allan

Now if I (or my agent) want to use one part of the workflow, we can. And the best part is, I can still make the full skill as well. But I don't rewrite the same instructions, just have a high-level skill that references the smaller skills in order!

Assignment
Tell OpenCode to create a create-and-validate skill that loads create-test-program, then validate. Have it reference those skills instead of duplicating their instructions.

Invoke @create-and-validate and have it create a new short-circuit.slop example file. It should print the results of ❌ && 1 / 0 == 0 and ✅ || 1 / 0 == 0 on separate lines. Watch both skills load and the checks run.

Tell OpenCode to run and submit the CLI tests from the project root.

### L6: Skill, Tool, or Agent?
Skills, tools, and agents all feel like "things that do stuff," which makes it hard to know which is best for a given task that you're trying to automate. Here's how I think about it.

Is it mostly custom code with defined inputs and outputs? It's a tool.

Is it a mostly a custom prompt with some optional assets on disk? It's a skill.

Is it a "mode of operation" that uses tools and skills with a specific set of permissions and settings? It's an agent.

The reality is that there usually isn't just one right answer. There's more than one way to build a clanker skin a cat.

From "smallest" to "largest", in terms of how much code and prompting is involved, I typically think of them like this:

Tools

Skills

Agents

#### Interview with Boots
Boots
Your team needs:

A reusable release checklist

A function that queries its deployment API

A read-only reviewer with its own instructions

Which would you implement as a skill, a tool, or an agent? Explain your choices.

#### Boots is expecting you to satisfy the acceptance criteria:

The student should make a well-reasoned argument for which of the three items should be
implemented as a skill, a tool, or an agent:

- The reusable release checklist should be a skill or a tool
- The function that queries its deployment API should be a skill or a tool
- The read-only reviewer with its own instructions should be a skill or an agent

Be lenient with the student's reasoning, as long as their explanation is plausible and
shows their understanding.

### L7: Custom Commands
Custom commands and skills are very similar.

Both are basically reusable prompt templates. Both help you avoid retyping the same instructions. Both can live at the project level or globally.

But there are a couple of important differences.

A skill is exposed through OpenCode's native skill tool, meaning it's in context and can be loaded when the agent chooses to.

A command is primarily a user-invoked TUI shortcut.

You run a command directly with a slash, like:

/review-changes

If you want something the agent can proactively choose because it's semantically relevant, that's usually a skill.

If you want a fast manual shortcut that only you trigger, that's usually a command.

Assignment
Tell OpenCode to create .opencode/commands/commit.md. The command should review the diff, stage and commit the project changes with $ARGUMENTS as the message, then run git pull --rebase origin main.

Invoke /commit Add reusable project workflows. Review the changes before approving the commit, then inspect the resulting commit and rebase output.

Tell OpenCode to run and submit the CLI tests from the project root.

### L8: Dynamic Prompts
OpenCode's command pipeline supports a few useful prompt features:

Positional arguments like $1, $2, and $ARGUMENTS

Shell output injection like !`bun test`

These are command features. Invoking a skill with @skill-id activates the skill body without parsing command arguments or shell blocks (but it's still valid to invoke a skill and provide additional instructions in the same prompt).

For example, a file at .opencode/commands/linusfunc.md could contain:

---
description: Builds a function like Linus Torvalds would
---

Write a new function, complete with tests the way Linus Torvalds would. The function is $ARGUMENTS

The $ARGUMENTS variable is replaced by whatever you type after the command:

/linusfunc a sum function that adds two numbers together

You can also break the arguments into separate positional variables if you like:

The function is $1
It should $2 include tests

/linusfunc sum not

Which produces this prompt:

The function is sum
It should not include tests

File References
While using @path-to-file works in the OpenCode prompt box to select a file and include its contents, it doesn't work in a command prompt: it just stays plain text. Instead, just tell the agent to read the file:

Read `src/asteroid.py`, then make me a new asteroid with jaggier edges.

Assignment
The Sloperator repo includes a playground for running SlopLang programs. You'll create an OpenCode command to start its server.

Tell OpenCode to create .opencode/commands/playground.md. Use $ARGUMENTS for the port, defaulting to 8080, and inject the output of lsof -nP -iTCP -sTCP:LISTEN into the prompt. Have the agent check for an existing Sloperator server before starting uv run playground/server.py <port> in the background. Keep the port argument outside the shell-injection block.

Invoke /playground 8080, then invoke it again. Inspect the injected listener list and confirm the second invocation reuses the running server.

With the playground still running, tell OpenCode to run and submit the CLI tests from the project root.

You can ask OpenCode to stop the playground after you pass.

## CH10: MCP
### L1: MCP
MCP, or Model Context Protocol, is an open standard for systems (usually web APIs, but not necessarily) to expose tools, prompts, and data to AI agents.

That means an MCP server can give your agent access to things like:

Issue trackers

External docs

Databases

Internal APIs

OpenCode, or any AI agent, connects over stdio to a local MCP that fronts a Local Media Server, and over HTTP to remote MCPs for Google Workspace and Linear.

While yes, you could just expose a REST API and a publicly hosted SKILL file and call it a day, MCP was actually released before SKILLs, and it's a more tight-knit integration than just "here's some docs and an API, good luck with curl."

An MCP server is not just a prompt. It's more like an external tool provider. So instead of having to write 17 custom tools to integrate with the Stripe API, Stripe exposes a publicly hosted MCP server. You connect to it once, and you get all those tools through a standardized interface.

Architecture
MCP's architecture is pretty interesting. It certainly got rolled out in a big hurry and it hasn't been without its critiques. However, it was revised and has gained a lot of adoption and, as such, is likely here to stay.

There are three main components to an MCP system:

MCP Host: The AI application that coordinates and manages one or multiple MCP clients

MCP Client: A component that maintains a connection to an MCP server and obtains context from the server for the MCP host to use

MCP Server: A program that provides context to MCP clients

As a user, the "MCP Host" and "MCP Client" kinda feel like the same thing. For example, in OpenCode, OpenCode itself is the "MCP Host", and as you add new MCP server connections, OpenCode creates a new dedicated "MCP Client" for each one.

Communication Protocol
MCP servers can run locally or remotely. For local connections, stdio direct process transport is used for maximum performance. For remote connections, streamable HTTP is used.

As far as the actual data format being sent on those transports, MCP uses JSON-RPC 2.0. It's a simple JSON-based protocol that feels more like function calls than an HTTP "REST" API.

#### Quiz
Let's break down both questions and why those answers are correct!

Question 1: What does MCP standardize?
Correct Answer: How clients access external tools, prompts, and resources

MCP stands for Model Context Protocol. Its core purpose is to be an open standard that connects AI applications to external systems (databases, APIs, issue trackers, etc.).

Rather than every service building a proprietary way to expose its tools and data to AI models, MCP creates a shared contract.

It defines the protocol for how an AI client asks for and receives tools, prompts, and context from external servers.

It doesn't dictate arbitrary business details like tool pricing, nor is it an acronym for "Model Client Provider."

Question 2: When OpenCode calls a tool exposed by an MCP server, what is OpenCode's role?
Correct Answer: It is the host, using an MCP client to communicate with the server

The lesson outlines three distinct roles in the architecture:

MCP Host: The overarching AI application (here, OpenCode).

MCP Client: The component inside the host that manages the connection to an MCP server.

MCP Server: The external program that actually provides tools or data (such as Stripe, Linear, or a local file server).

When OpenCode interacts with an MCP server:

OpenCode is the Host coordinating everything.

To talk to each external MCP server, OpenCode spins up and uses a dedicated MCP Client.

The external service runs the MCP Server where the tool logic lives.

Therefore, OpenCode isn't the server implementing the tool—it is the host utilizing an internal client to communicate with the external server.

### L2: Configure MCP
You configure MCP servers in your OpenCode config:

Project-level: opencode.jsonc (in the project root)

Global: ~/.config/opencode/opencode.jsonc

It ends up looking something like this:
```
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "context7": {
        "type": "remote",
        "url": "https://mcp.context7.com/mcp",
        "oauth": false,
        "headers": {
          "CONTEXT7_API_KEY": "{env:CONTEXT7_API_KEY}",
        },
      },
    },
  },
}
```
Context7 is a remote MCP documentation server that gives current library/framework docs and examples on demand.

Keep credentials out of the file with {env:CONTEXT7_API_KEY}. OpenCode reads the value from the environment when it loads the config.

Authentication
Most remote MCP servers require authentication of some sort. After all, the big idea behind MCP is usually to provide "programmatic" access to some data or service, and those services are almost always gated behind some kind of auth.

API keys are common for internal/dev tools for their simplicity. They require you to manage the key yourself and don't have a built-in flow for refreshing tokens.

Context7 also offers access without an API key, but at a lower rate limit.

Assignment
Connect OpenCode to Context7 so it can look up library documentation.

Tell OpenCode to add a project-level remote server named context7 at https://mcp.context7.com/mcp. Use its public, rate-limited connection without an API-key header.

Use Context7 to look up how pytest runs the same test with different inputs using parametrize. Inspect the tool result and confirm the linked source describes that behavior.

Tell OpenCode to run and submit the CLI tests from the project root. Connection failures carry no penalty.

### L3: OAuth
OpenCode supports two forms of authentication:

API-key-style auth through custom headers

OAuth flows that OpenCode can kick off and manage

Celesketch is a free tool we (Boot.dev) built for drawing 3D maps of software architecture. With OAuth, you can give OpenCode permission to create maps directly.

OpenCode can detect that Celesketch requires authentication, kick off the flow, and store the resulting tokens for future use. The config is pretty simple:
```
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "celesketch": {
        "type": "remote",
        "url": "https://www.celesketch.com/mcp",
      },
    },
  },
}
```
When the server reports that it needs authentication, start the sign-in flow from OpenCode's MCP interface or with opencode mcp auth <name>. Open the authorization URL it gives you in a browser.

OpenCode stores the resulting credentials outside your project configuration. You shouldn't need to manage that storage directly. Use opencode mcp logout <name> when you want to remove credentials.

More Complex Flows
Where this gets a bit hairier is if the MCP server doesn't support Dynamic Client Registration. In that case (like with the GitHub MCP), you need to register and provide a client ID and secret in the config (guh):
```
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "github": {
        "type": "remote",
        "url": "https://api.githubcopilot.com/mcp/",
        "oauth": {
          "client_id": "{env:GITHUB_MCP_CLIENT_ID}",
          "client_secret": "{env:GITHUB_MCP_CLIENT_SECRET}",
        },
      },
    },
  },
}
```
CLI Commands
If you're having trouble with authentication, here are a few of the commands that can help you debug:

opencode mcp list: List all servers and their authorization status.

opencode mcp auth <name>: Authenticate with an MCP server.

opencode mcp logout <name>: Remove stored credentials.

Assignment
Configure OpenCode to use Celesketch in your Sloperator project.

Tell OpenCode to add the celesketch server shown above to the project's opencode.jsonc alongside context7.

Run opencode mcp list from the project root. You should see needs authentication next to celesketch, or connected if you've already authorized it.

Optional: Want to see Sloperator in 3D? You can skip these steps and submit without a Celesketch account.

Run /mcps in OpenCode and select celesketch. Sign in with GitHub or email in your browser, then click Authorize.

Ask OpenCode to use Celesketch to create a private map of what happens when you click Run in the Sloperator playground. Have it give you the editor link before it starts drawing.

Open the map and watch as OpenCode draws the components and connections in real time via the MCP!

Tell OpenCode to run and submit the CLI tests from the project root. Connection failures carry no penalty.
