#!/usr/bin/env bash
# Original exercise by Upkar Lidder (IBM). Rates are entered as a percentage.
set -eu
export LC_ALL=C
read -r -p "Enter the principal: " p
read -r -p "Enter rate of interest per year (%): " r
read -r -p "Enter time period in years: " t
for value in "$p" "$r" "$t"; do
  if [[ ! $value =~ ^([0-9]+([.][0-9]*)?|[.][0-9]+)$ ]]; then
    echo 'Use non-negative numbers.' >&2
    exit 1
  fi
done
awk -v p="$p" -v t="$t" -v r="$r" 'BEGIN {
  if (p > 1000000000 || t > 100 || r > 100) {
    print "Maximum 1 billion, 100 years and 100%." > "/dev/stderr"
    exit 1
  }
  interest = p * t * r / 100
  printf "Simple interest earned: %.2f\nFinal balance: %.2f\n", interest, p + interest
}'
