#!/usr/bin/env bash
# Simple Interest Calculator
# Formula: Simple Interest = (Principal * Rate * Time) / 100

set -euo pipefail

echo "======================================"
echo "       SIMPLE INTEREST CALCULATOR"
echo "======================================"

read -r -p "Enter principal amount: " principal
read -r -p "Enter annual rate of interest (%): " rate
read -r -p "Enter time period (in years): " time

# Validate numeric input (integer or decimal; no negative values).
number_regex='^[0-9]+([.][0-9]+)?$'

for field in principal rate time; do
    value="${!field}"
    if [[ ! "$value" =~ $number_regex ]]; then
        echo "Error: $field must be a non-negative number." >&2
        exit 1
    fi
done

# awk handles decimal arithmetic without requiring external calculator tools.
interest=$(awk -v p="$principal" -v r="$rate" -v t="$time" \
    'BEGIN { printf "%.2f", (p * r * t) / 100 }')

total=$(awk -v p="$principal" -v si="$interest" \
    'BEGIN { printf "%.2f", p + si }')

echo
echo "-------------- RESULT --------------"
printf "Principal amount : %s\n" "$principal"
printf "Interest rate    : %s%% per year\n" "$rate"
printf "Time period      : %s year(s)\n" "$time"
printf "Simple interest  : %s\n" "$interest"
printf "Total amount     : %s\n" "$total"
echo "------------------------------------"
