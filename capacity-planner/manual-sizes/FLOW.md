# Manual sizes approval flow

Status: The Power Automate flow is saved and enabled. The designer reports 0 errors and 0 warnings. On 3.Dec.2026 an end-to-end test succeeded: email, approval, GitHub workflow and independent browser retrieval were verified. The test entry was removed after verification. Flow: https://make.powerautomate.com/environments/Default-b67d722d-aa8a-4777-a169-ebeb7a6a3b67/flows/26fa40cd-8867-478c-87d7-7dac9c44dd8e/details

The planner opens an email addressed to Michael with subject `Supply_Center_Capacity_Planner_MANUAL_SIZES_Prpopsal`. The sender reviews and sends it. The message includes JSON between `MANUAL_SIZES_JSON_BEGIN` and `MANUAL_SIZES_JSON_END`. Power Automate monitors the inbox, requests approval from Michael, and, only on approval, sends a `manual_sizes_approved_v1` repository dispatch to GitHub. The dispatch contains schema `manual_sizes_v1`, approval outcome and the received email body.

`.github/workflows/manual-sizes.yml` and `.github/scripts/manual_sizes.py` validate the approved payload and add new, unique, positive cm² values to `capacity-planner/manual-sizes/manual-sizes.json`. Identical existing entries are no-ops; conflicting entries cause the whole proposal to fail without changing the file. Workflow runs serialize in a queue. The planner requests the current public repository file directly via the GitHub API because commits made with the Actions token do not automatically trigger a GitHub Pages build. GitHub unauthenticated API rate limits and network availability apply. Browser-saved overrides retain priority over shared defaults.

Monitor both the Power Automate run and the GitHub Actions run. A successful dispatch only means GitHub accepted the event; it does not prove that the database update succeeded. For conflicts or failures, review the run before correcting and resubmitting. A user must send each prepared email; mailto cannot send it automatically.

