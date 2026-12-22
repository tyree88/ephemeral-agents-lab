# Ephemeral Agents · Facilitator guide

**Send only the developer ZIP.** Do not send participants this guide, the dashboard or the reference solution, and do not point them to the ephemeral-agents repository. It is public, and its pull request 222 holds the answer, so ask whether they had already seen it. This study tests whether someone can adopt the library from generic docs and whether they have a reason to use it again. No participant data has been collected yet.

## Invite

> Would you spend up to 30 minutes trying a local Python library in a small sample app? Please use a laptop with Python 3.12+ and venv. No accounts or customer data. Extract the ZIP and start with README.md. Work without AI or coaching for this round. The runner keeps a local progress log. You can review and choose whether to return response.json, even if you stop early. A sentence about your hardest moment would help too. It's fine to decline or stop.

## Run a first round

Recruit five Python developers who maintain tools or agent workflows. Include people who already have permission checks. Invite individually. Keep the kit and time limit identical. Record invitations, starts you can confirm, and missing responses separately. An unreturned report is unknown. A small sample can expose repeat problems but cannot size a market.

1. Before the task, ask “Tell me about the last time you had to change access while a job was running. What happened? What did you use?” Avoid pitching a solution. Record if the example was hypothetical.
2. Ask for permission before observing or taking notes. No recording required. Keep company names and sensitive details out of your notes. A developer may run the trial alone. Start timing before reading the guide. Separately note extraction problems or Python failures that occur before the timer starts.
3. Do not coach or reveal prior times. If they stall, ask “What did you expect?” and “Where would you look next?” Note elapsed time, observed behavior, recovery and any help. If they need a hint, mark the result assisted and continue. Treat voluntary AI-assisted runs as a separate group.
4. At 30 minutes ask them to finish even if blocked. Invite them to review the response before sharing. If they consent, save each file in its own folder or rename by trial ID. Keep any contact information separate. Agree on a deletion date.
5. Open dashboard.html locally and select the returned files together. The dashboard makes no requests and stores no data. It deduplicates by random trial ID. Reload to clear. Times are elapsed wall seconds, including reading and interruptions, excluding survey time. The median considers only people who reached that step. A pass is the first successful run of the exercise, not a certification of all requirements.

## Diagnose friction

Review individual timelines alongside the developer's account. Version 2 records an unchanged starter as an unscored baseline. A changed file counts as an implementation attempt, even if the only edit was formatting. Version 1 check failures appear separately as unclassified because those reports did not record whether the starter was changed. A failed check counts the first step that stopped each attempt. Stuck time runs from a marker to the next resume, pass or stop. A stop while stuck is unresolved. Unmarked thinking time cannot be classified. If someone gets stuck twice at one stage or two people name the same problem, inspect that step before adding features.

Compare the first self-reported ready marker with the first verified check for each step. A developer may mark several steps together. Missing markers stay blank. The first observed file save is the last modification time seen at the first check of a changed app. It cannot tell which feature was implemented or when the developer began work. Separate those observations from the elapsed time of a test run.

Read the effort survey alongside the blocker counts. People can struggle without marking a blocker. The adoption card excludes skipped and missing answers. Inspect the choice column to distinguish “unsure” from choosing another approach. Keep AI dry runs in a separate dashboard session.

For a consenting code walkthrough, check the 60-second deadline, live authenticated channel lookup, stable retry keys, distinct jobs, required library use, output filtering, and absence of other delivery paths. The short automatic check does not wait for expiry or prove these under every condition. Do not request proprietary code.

## Separate adoption from usability

After the task, ask these questions before offering help.

- Which existing check would this replace? Which would you keep?
- For the last real incident you described, what would be different? What would you still need to build?
- What would you choose today? What would make you reject this library?
- Is there a concrete read in your own project you would try next? If yes, can we check back in one week? It is fine to say no.

At day seven ask “What did you actually try, and what happened?” Record the strongest observed action. Distinguish no response, declined, no action, read/shared, tried on another synthetic example, integrated in their own sandbox, repeated use and team evaluation. Ask for a brief description of the outcome, never code or customer data. A survey yes, a demo pass and a repeat integration are three different signals. None establishes willingness to pay.

## Decision rules for this round

Suggested targets, set before recruiting. With five developers, aim for at least four unaided passes within 30 minutes and three first protected reads within ten minutes. Investigate repeated errors, any mistaken disclosure or any reliance on a hint. If two independent developers try it in their own sandbox within seven days, pursue those pilots. If they succeed here but nobody tries it again, revisit urgency and existing alternatives before adding APIs. Report raw counts and unknowns. Avoid comparing human times with agent benchmarks.

Use follow-up.csv for one row per random trial ID. Log observed actions and voluntary commitments separately. Record friction in your own words. Do not paste untrusted participant text into spreadsheets.
