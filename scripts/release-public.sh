#!/bin/bash

# ═══════════════════════════════════════════════════════════════════════════════
# RELEASE TO PUBLIC REPOSITORY SCRIPT
# ═══════════════════════════════════════════════════════════════════════════════
#
# This script syncs the private repository to the public repository,
# excluding sensitive files and documentation.
#
# Usage: ./scripts/release-public.sh [--dry-run]
#
# ═══════════════════════════════════════════════════════════════════════════════

set -euo pipefail

# Configuration
PRIVATE_REPO_PATH="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PUBLIC_REPO_NAME="sovereign-tui"
PUBLIC_REMOTE="public"  # Name of the git remote for public repo

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Files and directories to exclude from public release
EXCLUDED_PATHS=(
    "documentation/"
    "scripts/"
    "prototypes/"
    ".github/copilot-instructions.md"
    ".env"
    ".env.local"
    ".env.*.local"
)

# ═══════════════════════════════════════════════════════════════════════════════
# Helper Functions
# ═══════════════════════════════════════════════════════════════════════════════

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# ═══════════════════════════════════════════════════════════════════════════════
# Pre-flight Checks
# ═══════════════════════════════════════════════════════════════════════════════

preflight_checks() {
    log_info "Running pre-flight checks..."

    # Check if we're in a git repository
    if ! git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
        log_error "Not inside a git repository!"
        exit 1
    fi

    # Check for uncommitted changes
    if ! git diff-index --quiet HEAD --; then
        log_error "You have uncommitted changes. Please commit or stash them first."
        exit 1
    fi

    # Check if public remote exists
    if ! git remote get-url "$PUBLIC_REMOTE" > /dev/null 2>&1; then
        log_warning "Public remote '$PUBLIC_REMOTE' not found."
        log_info "Add it with: git remote add $PUBLIC_REMOTE <public-repo-url>"
        exit 1
    fi

    log_success "Pre-flight checks passed!"
}

# ═══════════════════════════════════════════════════════════════════════════════
# Main Release Process
# ═══════════════════════════════════════════════════════════════════════════════

create_release_branch() {
    local branch_name="release-$(date +%Y%m%d-%H%M%S)"
    log_info "Creating release branch: $branch_name"
    
    git checkout -b "$branch_name"
    echo "$branch_name"
}

remove_excluded_files() {
    log_info "Removing excluded files and directories..."
    
    for path in "${EXCLUDED_PATHS[@]}"; do
        if [ -e "$path" ]; then
            log_info "  Removing: $path"
            rm -rf "$path"
            git rm -rf --ignore-unmatch "$path" > /dev/null 2>&1 || true
        fi
    done
    
    log_success "Excluded files removed."
}

create_release_commit() {
    log_info "Creating release commit..."
    
    git add -A
    git commit -m "Release $(date +%Y-%m-%d)" --allow-empty
    
    log_success "Release commit created."
}

push_to_public() {
    log_info "Pushing to public repository..."
    
    if [ "${DRY_RUN:-false}" = "true" ]; then
        log_warning "[DRY RUN] Would push to: $PUBLIC_REMOTE main"
    else
        git push "$PUBLIC_REMOTE" HEAD:main --force
        log_success "Pushed to public repository!"
    fi
}

cleanup() {
    log_info "Cleaning up..."
    
    # Go back to main branch
    git checkout main
    
    # Delete the release branch
    git branch -D "$1" > /dev/null 2>&1 || true
    
    log_success "Cleanup complete."
}

# ═══════════════════════════════════════════════════════════════════════════════
# Main Execution
# ═══════════════════════════════════════════════════════════════════════════════

main() {
    echo ""
    echo "═══════════════════════════════════════════════════════════════"
    echo "            SOVEREIGN TUI - PUBLIC RELEASE SCRIPT              "
    echo "═══════════════════════════════════════════════════════════════"
    echo ""

    # Parse arguments
    DRY_RUN=false
    if [ "${1:-}" = "--dry-run" ]; then
        DRY_RUN=true
        log_warning "Running in DRY RUN mode - no changes will be pushed"
    fi

    cd "$PRIVATE_REPO_PATH"
    
    preflight_checks
    
    local release_branch
    release_branch=$(create_release_branch)
    
    # Trap to ensure cleanup on exit
    trap "cleanup '$release_branch'" EXIT
    
    remove_excluded_files
    create_release_commit
    push_to_public
    
    echo ""
    log_success "═══════════════════════════════════════════════════════════════"
    log_success "                    RELEASE COMPLETE!                          "
    log_success "═══════════════════════════════════════════════════════════════"
    echo ""
}

main "$@"
