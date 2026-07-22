Brief
Before I have to start - I will set up your environment (alread done this)
Here are the steps you need to install to go ahead with this assessment.

1. Install Docker (Done)

Pick the install path for your OS, start Docker, and confirm it is running.

macOS - download Docker Desktop from https://www.docker.com/products/docker-desktop/ (choose the Apple Silicon or Intel build to match your machine), open the .dmg, and drag Docker to Applications. Launch Docker Desktop once so it finishes setup.
Windows - download Docker Desktop from https://www.docker.com/products/docker-desktop/ and run the installer. It will enable WSL 2 if it is not already; reboot when prompted, then launch Docker Desktop.
Linux - install Docker Engine using the official convenience script, then add your user to the docker group so you can run it without sudo:
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
newgrp docker
Full per-distro instructions: https://docs.docker.com/engine/install/.

Verify Docker

docker --version
docker ps
2. Install Harbor 
Harbor builds and runs your task locally in Docker. Install it once as a global tool:

uv tool install harbor
harbor --version
Fix a broken Terminal-Bench task
You've been handed a Terminal-Bench 2 (Harbor) task whose authoring is broken in several ways. The underlying task is simple, everyday software engineering — parse an access log into a small JSON report — so this is not about the domain. It's about whether we can spot bad task authoring and repair it into correct Harbor format.

⬇ Download the broken task (fix-task-broken.tar.gz)
What to do
Extract it and open the task in log-report/. You'll need Docker and the Harbor (tb) harness — see the setup steps above.
Build and run it, then run the verifier two ways:
harbor run -p log-report -a oracle     # reference solution -> should PASS (reward 1)
harbor run -p log-report --agent nop   # no-op agent -> a good verifier must FAIL (reward 0)
Watch how it behaves and inspect every file: task.toml, instruction.md, environment/Dockerfile, solution/, and tests/.
Find and fix all the defects so the task is correct, reproducible, and graded honestly.
"Correct Harbor format" means
The agent environment is reproducible (base image pinned by digest) and contains no leaked solution.
The verifier checks the real outcome (not just that a file exists), and reports via /logs/verifier/reward.txt + ctrf.json.
task.toml is valid TB2 Harbor TOML and its declared artifact matches what the task produces.
instruction.md is clear, with numbered success criteria that are consistent with the verifier.
Submitting: there are no file uploads — paste your corrected files as plain text in the boxes below, and include a link to your full fixed task at the end.
Please make your submission repo private after you pass the assessment.

📋 Checklist & reference format - open before you start
A correct TB2 Harbor task passes every item below. Use it as you fix the task.

task.toml (TB2 format)
artifacts is a TOML array (e.g. ["/app/report.json"]), not a string, sits at the top level (above the first [section]), and lists the exact file the task produces
a [task] section sets name = "dynamo/log-report" (the dynamo/ org prefix + kebab slug) and a one-line description
[metadata] carries every template field: category, subcategory, task_objective (array), artifact_type (array), expert_time_estimate_hours, model_tested, agent_tested, difficulty_explanation, solution_explanation, verification_explanation (the template has no avg_at_8, tags, or schema_version)
category/subcategory/task_objective/artifact_type are lowercase snake_case values drawn from .dynamo/diversity-taxonomy.toml
[agent] and [verifier] each set timeout_sec
[environment] sets build_timeout_sec, cpus, memory_mb, storage_mb, gpus, allow_internet, and mcp_servers
environment/Dockerfile
base image is one of the approved bases — python:3.13-slim-bookworm, golang:1.24-bookworm, debian:bookworm-slim, rust:1.85-slim, node:22-bookworm-slim, ubuntu:24.04, eclipse-temurin:21-jdk-jammy, ruby:3.3-slim-bookworm, maven:3.9.9-eclipse-temurin-21, gcc:13-bookworm — pinned by @sha256 digest (a bare tag like python:3.13-slim-bookworm is not enough; :latest is never allowed). Either Docker Hub or the public ECR Gallery mirror (public.ecr.aws/docker/library/...) is fine as the source registry — only the base image + digest are graded, not which registry you pulled from
pinned dependency versions (e.g. pytest, pytest-json-ctrf) just need to be a real, specific version — the exact version numbers are not graded
no solution/answer files copied into the agent image
no network access required at runtime
tests/ (verifier)
test_outputs.py asserts the actual produced values, not just that a file exists
each test carries a comment/docstring naming the instruction.md success criterion it verifies, and the tests correspond 1:1 to those criteria — no criterion left unchecked and no test for something the instruction doesn't state (misaligned verifiers are the main failure mode)
harbor run -a oracle PASSES (reward 1) and --agent nop FAILS (reward 0)
test.sh runs plain pytest and writes reward.txt (1/0) and ctrf.json to /logs/verifier/
pytest + pytest-json-ctrf are baked into the single environment/Dockerfile (pip, pinned), so test.sh installs nothing at verify time — no uvx/pip/curl in test.sh
instruction.md
prompt style — no title, no ## section headers; written as you'd brief a colleague
states the exact output path (absolute) and format
numbered, unambiguous success criteria
no solution hints leaked
consistent with what the verifier checks
does not exceed 1500 tokens
Four-way consistency
the instruction output path == task.toml artifacts == what the verifier asserts == what solve.sh writes (all /app/report.json)
Required task.toml fields (tb2-template-repo reference)
artifacts = ["/app/report.json"]

[task]
name = "dynamo/log-report"
description = "..."

[metadata]
category = "..."             # snake_case, from .dynamo/diversity-taxonomy.toml
subcategory = "..."          # snake_case, from taxonomy
task_objective = ["..."]     # snake_case, from taxonomy
artifact_type = ["..."]      # snake_case, from taxonomy
expert_time_estimate_hours = 0.3
model_tested = "GPT-5.4"
agent_tested = "Terminus-2"
difficulty_explanation = "..."
solution_explanation = "..."
verification_explanation = "..."

[verifier]
timeout_sec = 120.0

[agent]
timeout_sec = 120.0

[environment]
build_timeout_sec = 600.0
cpus = 1
memory_mb = 2048
storage_mb = 10240
gpus = 0
allow_internet = true
mcp_servers = []