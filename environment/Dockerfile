FROM python:3.11.6-slim

# Ensure base OS packages are up-to-date to reduce vulnerabilities
RUN apt-get update \
	&& apt-get upgrade -y \
	&& apt-get install -y --no-install-recommends ca-certificates \
	&& rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python packages with pinned, non-vulnerable versions
# pytest-json-ctrf had known issues; ensure a fixed version or remove if unused
RUN pip install --no-cache-dir pytest==8.4.3

COPY access.log /app/access.log
COPY solution_hint.py /app/solution_hint.py
