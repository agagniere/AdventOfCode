#! /bin/bash

set -e # Exit on fail
set -u # Exit if using an undefined variable
set -o pipefail # A pipe fails if one of its command fails
shopt -s extglob lastpipe # Persist hashmap values outside of loops

declare -A stars # Declare a hashmap

FIRST_SHORT_YEAR=2025 # Years from this one on only have 12 days

# Only take into account files tracked by git (newline-separated, with a leading newline)
tracked=$'\n'$(git ls-files)

# Usage: is_tracked <path prefix>
is_tracked() {
    [[ $tracked == *$'\n'"$1"* ]]
}

old_folders=()
new_folders=()
for folder in $(git ls-files | grep -oE '^[0-9]{4}/' | sort -u)
do
    if (( ${folder%/} >= FIRST_SHORT_YEAR ))
    then
        new_folders+=("$folder")
    else
        old_folders+=("$folder")
    fi
done

# Usage: print_table <number of days> <folder>...
print_table() {
    local days=$1
    shift
    local folders=("$@")
    local folder i

    printf "| Day "
    for folder in "${folders[@]}"
    do
        printf "|[${folder%/}](https://adventofcode.com/${folder%/})"
    done
    echo "|"

    printf "| --: "
    for folder in "${folders[@]}"
    do
        printf "| :--------: "
        stars[$folder]=0
    done
    echo "|"

    for i in $(seq -w "$days")
    do
        printf "| $i  "
        for folder in "${folders[@]}"
        do
            printf "|"
            is_tracked "$folder$i/first" && printf ":star": && stars[$folder]=$(( ${stars[$folder]} + 1 ))
            is_tracked "$folder$i/second" && printf ":star:" && stars[$folder]=$(( ${stars[$folder]} + 1 ))
            is_tracked "$folder$i/solve" && printf ":star::star:" && stars[$folder]=$(( ${stars[$folder]} + 2 ))
        done
        printf "\n"
    done

    printf "| Total"
    for folder in "${folders[@]}"
    do
        printf " | %i" ${stars[$folder]}
        counter=$(( counter + ${stars[$folder]} ))
    done
    printf "\n"
}

counter=0

print_table 12 "${new_folders[@]}"
printf "\n"
print_table 25 "${old_folders[@]}"

printf "\nTotal stars: %i\n" $counter
