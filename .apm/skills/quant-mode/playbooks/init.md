# Playbook: init

Set up a research workspace folder in the user's home directory, either from a GitHub repository or from an empty folder. The workspace records its setup in `env.md` and the owner's goal in `README.md`. Every other playbook reads those two files instead of asking again.

## When to use
- The owner says "init", "set up a workspace", or names a new project folder.
- Any other playbook starts and the workspace has no `env.md` or no `README.md`. Run init first, then go back to that playbook.

## Inputs
- Where to start from: a GitHub repository URL, or an empty folder.
- The folder name or path under the user's home directory.

## Steps
1. **Check the folder structure.** Clone the repository, or create the empty folder, if it does not exist yet. Do not commit or push anything. Then check that the root has these folders:
   ```
   <root>/
     spec/        trading specifications
     research/    one subfolder per idea
     src/         strategy and research code
     tests/       unit and integration tests
     backtests/   backtest runs and their results
   ```
   Create only the folders that are missing. Never rename, move, overwrite or delete anything that already exists. Report which folders were already there and which you created.
2. **Write `env.md` if there isn't one.** If it exists, read it and only fill gaps. Ask the owner in one message for anything you cannot find in the repository, and say what you will assume if left blank. It records:
   - **Language:** for example Python. Use the one the repository already uses, if any.
   - **Language version:** the exact version, for example from the repository's settings files or by running the interpreter. Do not guess it.
   - **Key libraries and their versions**, if the repository pins them.
   - **Data source:** what it is (for example a local SQL database file, a CSV folder, or a data provider) and where it is. For a provider, record the name of the environment variable that holds its key, never the key itself.
   - **Benchmark:** SPY, unless the owner says otherwise.
   - **Created** date.
3. **Write `README.md` if there isn't one.** It states what the owner expects from this workspace, in the owner's words. Ask for it if it isn't given. For example: "Build a portfolio whose return beats SPY's return, with a smaller drawdown than SPY, over the same period." Include the goal, the universe or markets in scope, any limits (for example no margin or borrowed money), and what "done" looks like. This goal is for the whole portfolio. It is not a pass mark for a single idea: each idea still sets its own pass levels in `quick-test`.
4. **Protect secrets.** If there is no `.gitignore`, add one that excludes environment files, keys and large data files. Never write a key, password or token into any file.
5. **Check the data source opens.** Read a few rows or make one small request. Report what came back: tables or fields found, date range, and number of tickers. Do not report numbers you did not read.
6. **Point to the next step.** A new data source goes through `data-check`, including its integration test, before any formal test or backtest. Otherwise the next step is usually `paper-to-idea`.

If setup needs code, it follows `references/core-standards.md` (Code standard).

## Skills used
- `quant-mode` references: `core-standards.md`
- `work-ledger`
- `delegate-coding-cursor`, only if setup needs code beyond folders and these files
- `write-clean-codes`, only if setup needs code
- `data-check` playbook, for a new data source

## Verification gate
- All five folders exist: `spec/`, `research/`, `src/`, `tests/`, `backtests/`.
- `env.md` names the language and its exact version, and the data source. Anything assumed is marked as an assumption.
- `README.md` states the owner's goal in the owner's words.
- No secret appears in any file the playbook created.
- Nothing that existed before was overwritten or deleted.
- The data source was opened, and the report shows what was actually read.
- Code met the Code standard (tests passed before the run).

## Output
A short setup note: the workspace path, the folders found and created, the language and version, the data source and how it was checked, the goal from `README.md`, any assumptions, and the next playbook to run.