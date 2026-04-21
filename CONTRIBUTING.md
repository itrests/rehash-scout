# Contributing to Crypto Allocation Scout

Thank you for your interest in contributing! This skill learns from user feedback and improves over time.

## How to Contribute

### 1. Report Opportunities

If you find a valuable contribution opportunity that the scout missed:
- Open an issue with project name, opportunity type, and source link
- Tag with `new-opportunity`

### 2. Improve Analysis

If the scout incorrectly analyzed an opportunity (false positive/negative):
- Use the feedback mechanism in Hermes Agent
- Or open an issue with `analysis-improvement` tag

### 3. Add Project Sources

To add new projects to the watchlist:
1. Edit `project-watchlist.json`
2. Add project with official links
3. Specify what to monitor for
4. Open PR

### 4. Code Contributions

- Fork the repository
- Create a feature branch
- Submit PR with clear description

## Skill Improvement Process

The skill uses a learning loop:

1. **Detection**: Scout finds opportunities from sources
2. **Analysis**: Hermes-4-405b analyzes legitimacy and value
3. **User Action**: User participates (or not)
4. **Feedback**: User provides rating (1-5) and notes
5. **Learning**: Skill updates patterns based on feedback

### Feedback Format

When providing feedback to the skill:

```
Rating: 4
Comment: Found valuable compute opportunity, but missed the deadline warning
Actual reward: 500 tokens after 2 weeks
Time spent: 8 hours
Worth it: yes
```

## Development Setup

```bash
# Clone the skill
git clone https://github.com/[your-username]/crypto-allocation-scout.git

# Install dependencies
pip install -r requirements.txt

# Test locally
python scout.py "Monad"

# Run tests
pytest tests/
```

## Project Structure

```
crypto-allocation-scout/
├── skill.yaml              # Skill manifest
├── scout.py                # Main implementation
├── project-watchlist.json   # Projects to monitor
├── README.md               # Documentation
├── CONTRIBUTING.md         # This file
├── LICENSE                 # MIT
└── tests/                  # Test suite
```

## Recognition

Contributors will be acknowledged in:
- README.md contributors section
- Release notes
- Skill metadata

## Questions?

Open an issue with `question` tag or reach out on Hermes Agent Discord.
