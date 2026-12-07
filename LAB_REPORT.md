# LAB REPORT — CI/CD with GitHub Actions

Application: **Notes API** — a small FastAPI service with an in-memory store.
Repository: `<owner>/notes-api`

This report is filled in lab by lab. Every lab has a short description of what
was built, the required screenshots (stored under `docs/screenshots/<lab>/`)
and written answers to the lab questions.

---

## Lab 1 — Git Workflow and Pull Requests

### What was built

<!-- summary: repo creation, branch protection, PRs, merge strategies, conflict -->

### Screenshots

<!-- docs/screenshots/lab1/*.png -->

### Merge history

```text
<!-- git log --oneline --graph --all output -->
```

### Answers

**Why is committing directly to `main` a bad idea?**

<!-- answer -->

**What is the difference between the three merge options, and when would you use each?**

<!-- answer -->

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
