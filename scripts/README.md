# Scripts Directory

This directory contains development and release scripts that are **NOT** included in the public repository.

## Available Scripts

### `release-public.sh`

Syncs the private repository to the public repository, excluding sensitive files.

**Usage:**
```bash
# Actual release
./scripts/release-public.sh

# Test without pushing
./scripts/release-public.sh --dry-run
```

**What it does:**
1. Creates a temporary release branch
2. Removes excluded directories (`documentation/`, `scripts/`, `prototypes/`)
3. Creates a clean release commit
4. Force-pushes to the public repository's `main` branch
5. Cleans up the temporary branch

## Setup

Before running the release script, configure the public remote:

```bash
git remote add public git@github.com:YOUR_USERNAME/sovereign-tui.git
```
