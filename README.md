# Crypto Allocation Scout

Hermes Agent skill for monitoring crypto projects and finding real contribution opportunities.

## What it does

Takes a project name and continuously monitors for ways to contribute:
- Compute runs (incentivized nodes, validators)
- Testnet tasks and campaigns
- Open bounties and bug hunts
- GitHub issues and PRs
- Documentation contributions
- Model/API testing
- Ambassador programs
- Governance participation

## Output

Daily digest with:
- Summary of new opportunities
- Important changes in existing programs
- Actionable tasks with difficulty/time estimates
- Risk assessment (scam indicators, legitimacy checks)
- Source links (Discord, Twitter, official docs, GitHub)

## Priority Sources

1. Official Discord announcements
2. Twitter/X official accounts
3. Telegram official channels
4. GitHub issues/discussions
5. Documentation and blog
6. Governance forums (Snapshot, Discourse)

## Key Principles

- Separates confirmed facts from speculation
- Never recommends buying unofficial tokens
- Tracks actual contribution value, not just farming
- Provides evidence links for every opportunity
- Updates learning based on user feedback

## Installation

```bash
# For Hermes Agent
hermes skills add crypto-allocation-scout

# Or manually clone to skills directory
git clone https://github.com/[user]/crypto-allocation-scout.git ~/.hermes/skills/crypto-allocation-scout
```

## Usage

```
Monitor Monad for contribution opportunities

What's new with Celestia for contributors?

Find bounties and open tasks for Base ecosystem projects

Analyze contribution opportunities for Hyperlane
```

## Requirements

- Hermes Agent >= 0.9.0
- API keys: Optional (uses public sources)
- Context files: project-watchlist.json

## License

MIT
