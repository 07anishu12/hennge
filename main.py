import sys

sys.setrecursionlimit(5000)

def solve_single_case(count_line, values_line):
    try:
        expected_count = int(count_line.strip())
        number_strings = values_line.strip().split()
        
        if len(number_strings) != expected_count:
            return "-1"
            
        integers = map(int, number_strings)
        non_positives = filter(lambda x: x <= 0, integers)
        fourth_powers = map(lambda x: x * x * x * x, non_positives)
        total_sum = sum(fourth_powers)
        
        return str(total_sum)
        
    except (ValueError, IndexError):
        return "-1"

def process_test_cases(all_lines, current_index, remaining_cases, output_list):
    if remaining_cases == 0:
        return output_list
    
    if current_index >= len(all_lines) - 1:
        return output_list

    result = solve_single_case(all_lines[current_index], all_lines[current_index + 1])
    output_list.append(result)
    
    return process_test_cases(all_lines, current_index + 2, remaining_cases - 1, output_list)

def main():
    raw_input = sys.stdin.read().strip()
    if not raw_input:
        return

    lines = list(filter(None, raw_input.splitlines()))
    
    if not lines:
        return

    try:
        total_cases = int(lines[0])
        final_results = process_test_cases(lines, 1, total_cases, [])
        sys.stdout.write("\n".join(final_results))
        
    except ValueError:
        pass

if __name__ == "__main__":
    main()