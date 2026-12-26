#!/bin/bash
# Deploy hass-claude-usage to local Home Assistant config
set -e

SRC="$(dirname "$0")/custom_components/hass_claude_usage"
DEST="/home/trick/docker-services/hass-config/custom_components/hass_claude_usage"

sudo rsync -a --delete --exclude __pycache__ "$SRC"/ "$DEST"/

echo "Deployed to $DEST"
