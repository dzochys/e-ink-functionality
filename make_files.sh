#!/usr/bin/env bash

# Generate the printing files
touch ./required_files/current_black.png
touch ./required_files/current_red.png

# Generate a json file for checking differences
> ./required_files/last_shown.json

read -p "Press Enter to exit..."