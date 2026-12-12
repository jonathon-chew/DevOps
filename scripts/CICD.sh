#!/usr/bin/env bash

set -euo pipefail

# TODO: Make check the existance of tools repoflow + gh
# i'm thinking which to /dev/null and check the success of the last command

releaseNumber=$(repoflow --tags)
releaseName="$toolName-$releaseNumber"
dry="0"

while [[ $# > 0 ]]; do
  if [[ $1 == "--dry" ]]; then
    dry="1"
  fi
  shift
done

# ----------------------------
# Styling for clarity
# ----------------------------
GREEN="\033[1;32m"
RED="\033[1;31m"
YELLOW="\033[1;33m"
CYAN="\033[1;36m"
RESET="\033[0m"

# ----------------------------
# Step 1: Run all tests
# ----------------------------
echo -e "${CYAN} Running tests... ${RESET}"

if python -m unittest ./...; then
  echo -e "${GREEN} All tests passed! ${RESET}"
else
  echo -e "${RED} Some tests failed! ${RESET}"
  exit 1
fi

# ----------------------------
# Step 2: Check for unpushed changes
# ----------------------------
if [[ $dry == "0" ]]; then
gitResponse=$(git status --porcelain)
  if [ -z "$gitResponse" ]; then
    echo "${GREEN} Working tree clean — no changes to commit. ${RESET}"
  else
    echo "${RED} There are uncommitted changes: ${RESET}"
    echo " - Changes not staged for commit: $(git status --porcelain | grep '^ [MADRC]' | wc -l | tr -d ' ')"
    echo " - Changes staged for commit: $(git status --porcelain | grep '^[MADRC]' | wc -l | tr -d ' ')"
		exit 1
		# echo "Do you wish to continue? y/Y"
		# read userChoice
		# if $userChoice == "y" || $userChoice == "Y"; then
		# 		git add .
		# 		commitMessage=read "What would you like to update git with?"
		# 		git commit -m $commitMessage
		# else
		# 		exit 1
		fi	
	fi
fi

# ----------------------------
# Step 3: Incriment the tag version
# ----------------------------
if [[ $dry == "0" ]]; then
	echo -e "${CYAN} Updating git tags...${RESET}"
	if repoflow -i; then 
		echo -e "${GREEN} Successfully updated the tags!${RESET}"
	else
		echo -e "${RED} Failed to update the tags successfully !${RESET}"
		exit 1
	fi
fi


# ----------------------------
# Step len -1: Confirmed completed
# ----------------------------
echo -e "${GREEN} CI pipeline completed successfully!${RESET}"
