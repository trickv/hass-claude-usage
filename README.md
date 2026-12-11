# Claude Usage - Home Assistant Integration

A custom Home Assistant integration that monitors your Claude (Anthropic) subscription usage.

![Claude Usage Screenshot](screenshot.jpg)

## Sensors

- **Session Usage** - Current 5-hour session utilization (%)
- **Session Reset Time** - When the session limit resets
- **Week Usage** - Current 7-day utilization, all models (%)
- **Weekly Reset Time** - When the weekly limit resets
- **Weekly Sonnet Usage** - Current 7-day Sonnet utilization (%)
- **Weekly Sonnet Reset Time** - When the Sonnet weekly limit resets
- **Per-bucket limit sensors (dynamic)** - One sensor per entry in the API's `limits[]` array, created automatically as buckets appear: e.g. **Session Limit Usage**, **Weekly All Models Limit Usage**, **Weekly Fable Limit Usage**. State is the bucket's percent; `resets_at`, `severity`, `is_active`, `kind`, `model`, and `surface` are attributes. New models or surfaces appear as new sensors with no integration update; buckets that disappear from the payload read unavailable (history is preserved). Note: a model rename by Anthropic creates a new sensor (the API exposes no stable model id — `display_name` is the only identifier).
- **Promotional credit sensors (dynamic)** - One sensor per entry in the API's `promo_credits[]` array (e.g. **Claude Duet Promo Credits** for the Duet launch promo's weekly $500). State is dollars used this period; `limit_dollars`, `utilization` (%), `resets_at`, `ends_at` (when the promo itself expires), `program_id`, and `terms_line` are attributes. Promos that end read unavailable.
- **Extra Usage Enabled** - Whether extra usage is enabled
- **Extra Usage** - Extra usage utilization (%)
- **Extra Usage Credits** - Credits consumed this month
- **Extra Usage Limit** - Monthly credit limit
- **Credit Remaining** / **Credit Limit** / **Credit Reset Time** - The plan's dollar credit grant (USD left, its size, and when it resets), where the account has one

## Installation

### HACS (recommended)

1. Search for "Claude Usage" in HACS and install it
2. Restart Home Assistant
3. Go to Settings → Devices & Services → Add Integration → "Claude Usage"
4. Follow the instructions

### Manual

1. Copy `custom_components/hass_claude_usage/` to your HA `custom_components/` directory
2. Restart Home Assistant
3. Add the integration via the UI

## Setup

The integration uses Anthropic's OAuth flow:

1. When adding the integration, you'll be shown an authorization URL
2. Open the URL in your browser and log in to your Anthropic account
3. After authorizing, you'll be redirected to a page with an authorization code
4. Copy the code and paste it into the Home Assistant config flow

## Options

- **Update interval** - How often to poll the usage API (default: 300 seconds, min: 60, max: 3600).

## Dashboard

A pre-built dashboard is included in the `dashboards/` directory. To use it:

1. Go to Settings → Dashboards → Add Dashboard
2. Click the three-dot menu → "Edit Dashboard"
3. Click the three-dot menu again → "Raw configuration editor"
4. Copy the contents of `dashboards/claude_usage.yaml` and paste it
5. Click "Save"

Alternatively, you can manually add the cards to any existing dashboard by referencing the YAML file.

## Rate Limit

I have found Anthropic rate limits the usage API when you hit it too fast; usually a couple of dozen bursts in a minute is enough. The backoff time is around 24 hours, during which you won't be able to see your usage here, in Claude Code, or on https://claude.ai.  I recommend keeping the polling frequency at 300 :)

## Development

### Pre-commit Hook

Install the pre-commit hook to automatically format code before committing:

```bash
pip install pre-commit
pre-commit install
```

This will run black, isort, ruff, and other checks before each commit.

### Manual Formatting

```bash
pip install black isort ruff
black custom_components/hass_claude_usage/
isort custom_components/hass_claude_usage/
ruff check --fix custom_components/hass_claude_usage/
```

## License

MIT License - see [LICENSE](LICENSE) file for details.
