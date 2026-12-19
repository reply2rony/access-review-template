# Access Review Template

A starter, sample-only template for running a periodic user access review: who has access to which system, who approved it, when it was last reviewed, and what action to take (keep, change, or remove).

## What is inside

- `access-review-template.csv` — sample review register with fictional rows
- `docs/access-review-guide.md` — step-by-step guide to planning and running a review
- `scripts/access-review-summary.py` — starter learning script that summarises the CSV by decision and status
- `docs/diagram.png` — sample/demo diagram of the review flow

## How to use

1. Copy the CSV and replace the sample rows with your own system/user list.
2. Send each row to the system owner for a keep / change / remove decision.
3. Record the decision, reviewer, and date; follow up overdue rows.
4. Run the summary script: `python3 scripts/access-review-summary.py access-review-template.csv`

## Notes

Sample / demo material only. All names, systems, and dates are fictional. No real company data, no production use claim, no metrics. The script is a starter learning template.
