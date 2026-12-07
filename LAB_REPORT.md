# LAB REPORT — CI/CD with GitHub Actions

Application: **Notes API** — a small FastAPI service with an in-memory store.
Repository: [MeerMusabih/notes-api](https://github.com/MeerMusabih/notes-api)

This report is filled in lab by lab. Every lab has a short description of what
was built, the required screenshots (stored under `docs/screenshots/<lab>/`)
and written answers to the lab questions.

---

## Lab 1 — Git Workflow and Pull Requests

### What was built

- Public repository `MeerMusabih/notes-api`, starter app pushed to `main` in a single initial commit (`6ba6e3a`). Every change after that arrived through a pull request.
- Branch protection on `main`: pull request required, force pushes and deletions blocked, conversation resolution required, rules enforced for admins too.
- Five merged pull requests, each on its own short-lived branch and each merged with a different strategy to compare them:

| PR | Branch | Change | Merge strategy |
| -- | ------ | ------ | -------------- |
| [#1](https://github.com/MeerMusabih/notes-api/pull/1) | `feature/add-search` | `GET /notes/search?q=` | Merge commit |
| [#2](https://github.com/MeerMusabih/notes-api/pull/2) | `feature/add-stats` | `GET /notes/stats` | Squash and merge |
| [#3](https://github.com/MeerMusabih/notes-api/pull/3) | `fix/handle-blank-title` | Reject whitespace-only titles | Rebase and merge |
| [#4](https://github.com/MeerMusabih/notes-api/pull/4) | `docs/mention-search` | README intro mentions search | Merge commit |
| [#5](https://github.com/MeerMusabih/notes-api/pull/5) | `docs/mention-stats` | README intro mentions stats | Squash and merge |

- Proof that direct pushes are blocked (the rule applies to the owner as well):

```text
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: - Changes must be made through a pull request.
! [remote rejected] main -> main (protected branch hook declined)
```

### Merge conflict

`docs/mention-search` and `docs/mention-stats` were both branched from the same commit and both rewrote the first
sentence of the README. PR #4 was merged first; PR #5 then reported `CONFLICTING`. A second conflict appeared in the
same file around the project-layout code fence (` ``` ` versus ` ```text `).

Resolution steps:

1. `git checkout docs/mention-stats && git merge origin/main` — Git stopped with `CONFLICT (content): Merge conflict in README.md`.
2. Edited `README.md`, removing the `<<<<<<<` / `=======` / `>>>>>>>` markers and keeping the intent of **both** sides:
   the intro now reads *"…short notes with full-text search and usage statistics."*, and the code fence keeps the `text` language tag.
3. `git add README.md && git commit` — the merge commit records both parents.
4. Pushed, confirmed the PR flipped from `CONFLICTING` to `MERGEABLE`, then squash-merged it.

### Screenshots

![Repository home with README](docs/screenshots/lab1/01-repo-readme.png)
![Branch protection rule on main](docs/screenshots/lab1/02-branch-protection.png)
![Pull requests merged](docs/screenshots/lab1/03-pr-list-merged.png)
![PR #1 merged with a merge commit](docs/screenshots/lab1/04-pr1-merge-commit.png)
![PR #5 conflict banner](docs/screenshots/lab1/05-pr-conflict.png)
![Conflict markers in README.md](docs/screenshots/lab1/06-conflict-markers.png)
![PR #5 merged after conflict resolution](docs/screenshots/lab1/07-pr5-resolved-merged.png)
![Only main remains after branch cleanup](docs/screenshots/lab1/08-branches-after-cleanup.png)

### Merge history

`git log --oneline --graph --all` after all branches were deleted:

```text
* b5eaa34 Mention stats in the README introduction (#5)
*   4b5a5cc Merge pull request #4 from MeerMusabih/docs/mention-search
|\
| * f1a4cda Mention search in the README introduction
|/
* 6869e4c Reject blank and whitespace-only note titles
* dd10f7d Require Pydantic 2.x
* 0d72957 Add notes statistics endpoint (#2)
*   df25754 Merge pull request #1 from MeerMusabih/feature/add-search
|\
| * 3d6c14f Document the search endpoint in the README
| * 6016a05 Expose GET /notes/search endpoint
| * 7db652a Add case-insensitive search to the note store
|/
* 6ba6e3a Initial commit: Notes API with in-memory store and README
```

Reading the graph: PR #1 and PR #4 show merge commits with a visible side branch; PR #2 and PR #5 are single squashed
commits (`(#2)`, `(#5)`); PR #3's two commits sit directly on `main` with no merge commit because rebase replayed them.

### Answers

**Why is committing directly to `main` a bad idea?**

`main` is the branch that gets deployed, so a direct commit goes live without passing a review or the CI gate. A typo,
a failing test or a half-finished refactor breaks the shared branch for everyone and can ship a broken build. There is
also no checkpoint: nobody sees the diff before it lands, mistakes are harder to attribute, and there is no PR thread
where a reviewer can question a design decision. In practice it also causes late, painful conflicts, because people
only discover divergence when they finally push. Branch protection exists to turn "please do not push to main" from a
convention into a rule the server enforces, which the `GH006` rejection above demonstrates — even the repository owner
is blocked.

**What is the difference between the three merge options, and when would you use each?**

- **Create a merge commit** keeps every commit on the branch and adds a merge commit with two parents. History stays
  faithful and you can see exactly when a branch was integrated (PRs #1 and #4 above). It suits larger features where
  the individual commits are meaningful and you want the shape of the work preserved.
- **Squash and merge** compresses the branch into one commit on `main`. History becomes a clean, linear list of one
  commit per pull request (PRs #2 and #5). It suits messy work-in-progress branches, small changes, or teams that want
  `main` to read like a changelog — at the cost of losing the intermediate commits.
- **Rebase and merge** replays each commit onto `main` without a merge commit, giving linear history that still
  preserves individual commits (PR #3). It suits short, clean, well-written commit series. Because it rewrites commit
  hashes it should never be used on a shared branch someone else is working from.

Choose merge commits when the branch's internal history matters, squash when it does not, and rebase when the commits
are already clean and you want them without a merge bubble.

---

## Lab 2 — Continuous Integration with GitHub Actions

### What was built

### Screenshots

### Answers

**What triggers your workflow?**

**What would happen if you removed the `pull_request` trigger?**

**What is the difference between a job and a step?**

---

## Lab 3 — Improving Tests and the Pipeline

### What was built

### Screenshots

### Answers

**Why test on several versions?**

**What is the difference between a cache and an artifact?**

**Does 100 percent coverage mean your code has no bugs?**

---

## Lab 4 — Containers and Docker

### What was built

### Screenshots

### Answers

**What is the difference between an image and a container?**

**Why is tagging with the commit SHA better than only using `latest`?**

**Where did the token used for logging in come from, and did you have to create it?**

---

## Lab 5 — Load Testing

### What was built

### Performance goals

### Results

### Screenshots

### Answers

**What is the difference between a load test, a stress test, a spike test and a soak test?**

**Why is the 95th percentile more useful than the average?**

**Why is it risky to run heavy load tests against a production system or a shared server?**

---

## Lab 6 — Secrets, Environments and Deployment

### What was built

### Screenshots

### Answers

**What is the difference between secrets, variables and environment secrets?**

**What is the difference between continuous delivery and continuous deployment, and which one did you build?**

**If you accidentally commit a secret, what are the correct steps to take?**

---

## Lab 7 — Final Task

### What was built

### AI review of the workflows

### Rollback

### Screenshots

### Reflection

<!-- ~300 words -->
