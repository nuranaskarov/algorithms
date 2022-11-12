#!/bin/bash

target="$1"

function test() {
    local test_file="$1"
    test_file="${test_file#./}"
    
    local module_name="${test_file%.py}"
    module_name="${module_name//\//.}"

    local core_file="${test_file%_test.py}.py"
    if [[ -f "$core_file" ]]; then
        head -n 1 "$core_file" | sed 's/# Algorithm: //'
    fi

    python3 -m "$module_name"
}

if [[ -n "$target" ]]; then
    one_test=$(find . -type f -name "*${target}_test.py" -print -quit)
    if [[ -n "$one_test" ]]; then
        test "$one_test"
    else
        echo "No test found for '$target'"
    fi
else
    all_tests=$(find . -type f -name "*_test.py")
    for file in $all_tests; do
        test "$file"
    done
fi
