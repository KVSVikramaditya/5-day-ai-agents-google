# Daily Course-to-GitHub Workflow

Use this repeatable loop for each day of the [5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents) so every commit strengthens your portfolio.

## 1. Study & Complete the Kaggle Codelabs
- Read the day's whitepaper (or listen to the summary podcast).
- Run and experiment with the Kaggle notebooks.
- Take brief notes on architecture choices, trade-offs, and gotchas you encountered.

## 2. Sync Work into This Repository
For each day's folder (`day-0X-.../`):
1. **Save the cleaned notebook** under `notebooks/` (strip any printed API keys or tokens before committing).
2. **Refactor the key agent into `src/`** as clean, modular Python code using `google-adk` and `.env` configuration.
3. **Add or update tests** under `tests/` (or ADK eval sets on Day 4) so reviewers can verify your work with `pytest`.
4. **Update the day's `README.md`** with:
   - What you built and why
   - A Mermaid architecture diagram
   - Sample output / evaluation metrics
   - 3–5 concrete engineering takeaways
5. **Update the root `README.md` progress table** (`⬜ Planned` → `✅ Completed`).

## 3. Commit with Clean History
Use one feature branch (or PR) per day with conventional commit messages:

```bash
git checkout -b feat/day-01-agents
git status
pytest && ruff check .
git add day-01-intro-to-agents/ README.md
git commit -m "feat(day-01): add Gemini ADK agent and multi-agent workflow"
git push -u origin feat/day-01-agents
```

## 4. Security Checklist Before Every Push
- [ ] No real `GOOGLE_API_KEY`, `GEMINI_API_KEY`, or `kaggle.json` in tracked files
- [ ] No hardcoded secrets in `.ipynb` code cells or cell outputs
- [ ] `pytest` and `ruff check .` pass cleanly
