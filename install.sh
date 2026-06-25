#!/bin/bash
# Install all skills to the Copilot app-skills directory

if [[ "$OSTYPE" == "darwin"* ]]; then
  DEST=~/Library/Application\ Support/com.github.githubapp/app-skills
elif [[ "$OSTYPE" == "linux"* ]]; then
  DEST=~/.config/com.github.githubapp/app-skills
else
  echo "Unsupported OS: $OSTYPE"
  exit 1
fi

mkdir -p "$DEST"

for skill_dir in */; do
  skill_name="${skill_dir%/}"
  if [[ -f "$skill_dir/SKILL.md" ]]; then
    cp -r "$skill_dir" "$DEST/"
    echo "✓ Installed: $skill_name"
  fi
done

echo "Done. Restart GitHub Copilot to load the skills."
