# Campus Shuttle Stop Crowd Ranking Using Merge Sort

CISC 121 Project

## Chosen Problem

Campus shuttle stops can have different numbers of people waiting. This application ranks stops by crowd count, from highest to lowest, to help decide where an extra shuttle should be sent. It uses fictional example data and also accepts custom input; it does not use live shuttle information.

## Chosen Algorithm

Merge Sort divides a list into smaller halves until each contains at most one item. It then compares the crowd counts and merges the halves in descending order. I chose Merge Sort because it works on unsorted data, is easy to visualise and is stable when equal counts are handled by choosing the left item first. No built-in sorting function is used for the ranking.

Standard Merge Sort takes O(n log n) time and O(n) auxiliary space. Recording complete intermediate snapshots adds extra time and memory beyond the standard algorithm (up to O(n²) for this implementation). The application limits the dataset to 20 stops to keep the demonstration manageable.

### Input and assumptions

- Each line contains a stop name and a crowd count separated by a comma.
- Stops are represented as a list of tuples `(name, count)`, with a string name and integer count.
- Names must be non-empty and unique (case-insensitive); counts must be whole numbers from 0 to 10,000. At least one and at most 20 stops are allowed. Blank lines are ignored.
- No presorting is required. Equal counts preserve input order; ranking numbers show positions, not different levels of need for tied stops.
- Recommendations depend only on crowd counts, not shuttle capacity, schedules or travel time. If the highest count is zero, no extra shuttle is recommended. If multiple stops tie for the highest positive count, any of them may be selected.

## Demo

The example dataset produces the ranking Residence (40), Sports Centre (32), Library (25), Main Campus (18), Student Centre (12). It has 17 visualisation frames including the original and final lists.

### Original data
![Original data](screenshots/initial_visualisation.png)

### Dividing
![Dividing](screenshots/dividing_step.png)

### Comparing
![Comparing](screenshots/comparison_step.png)

### Final visualisation
![Final visualisation](screenshots/final_visualisation.png)

### Ranking and recommendation
![Ranking](screenshots/final_ranking.png)

Blue represents original data or the left half, purple the right half, orange the two stops being compared, and green the merged items. Intermediate charts show the current subgroup. The final ranking is calculated when the rank button is clicked; the navigation controls replay the recorded steps. Previous Step and Next Step move through the frames, Reset returns to the original data, and Final Result jumps to the last frame.

## Problem Breakdown & Computational Thinking

- **Decomposition:** Collect input, validate it, divide and merge the list, record the steps, display charts, and produce the ranking and recommendation.
- **Pattern recognition:** Repeatedly split the list and compare the first unprocessed item of each sorted half. Select the larger crowd count and repeat until one half is exhausted, then append the remaining items.
- **Abstraction:** Show stop names, crowd counts, comparison colours and explanations. Hide recursion stack details and internal indexes. Ignore passenger identities, routes and schedules.
- **Algorithm design:** Gradio receives text input, validation converts it to tuples, recursive Merge Sort produces the ranked list and snapshots, and Matplotlib displays each selected snapshot. Invalid input displays an error instead of a ranking.

```mermaid
flowchart TD
    A([Start]) --> B[Enter stop names and crowd counts]
    B --> C{Valid input?}
    C -->|No| D[Display error message]
    D --> B
    C -->|Yes| E[Record original list]
    E --> F[Recursively divide and merge by descending count]
    F --> G[Record splits, comparisons and merges]
    G --> H[Display ranking, recommendation and first chart]
    H --> I[Replay steps using navigation buttons]
    I --> J([End])
```

## Steps to Run

Tested locally using Python 3.14.2 on macOS, Gradio 6.33.0 and Matplotlib 3.11.2.

1. Download or clone the GitHub repository.
2. Open Terminal in the project folder.
3. Install dependencies:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   python3 app.py
   ```

5. Open the local URL displayed in Terminal (normally http://127.0.0.1:7860).
6. Enter stop data or use the example, click **Rank Shuttle Stops**, and explore the recorded steps.

The main files are `app.py` (interface, validation and charts), `merge_sort.py` (sorting and snapshots), `requirements.txt` (dependencies) and `screenshots/` (testing evidence).

## Render Link

- Live application: https://cisc121-shuttle-stop-crowd-ranking.onrender.com
- GitHub repository: https://github.com/adaeze9/CISC121_Shuttle_Stop_Crowd_Ranking

## Testing & Verification

The following manual tests were performed locally in IDLE or the Gradio application. Expected and observed results are recorded below.

| Test | Input | Expected | Actual | Result |
| --- | --- | --- | --- | --- |
| Normal dataset | 25, 12, 40, 18, 32 | 40, 32, 25, 18, 12 | Correct ranking; Residence recommended; 17 frames | Pass |
| Equal counts | Library 30; Residence 30; Sports Centre 15 | Preserve tie order; recommend either busiest stop | Library then Residence; both recommended | Pass |
| All zero | Three stops with 0 | No extra shuttle | Correct message | Pass |
| Single stop | Library, 15 | One ranked stop; two frames | Library first; two frames | Pass |
| Reverse order | 10, 20, 30, 40 | 40, 30, 20, 10 | Correct order; Main Campus recommended | Pass |
| Negative | Library, -5 | Reject | Crowd count cannot be negative. | Pass |
| Non-numeric | Library, hello | Reject | Crowd count must be a whole number. | Pass |
| Empty | Empty string | Reject | Please enter at least one shuttle stop. | Pass |
| Duplicate | Library, 25; Library, 10 | Reject | Duplicate shuttle stop: Library | Pass |
| Zero count | Library, 0 | Accept | [('Library', 0)] | Pass |
| Decimal | Library, 2.5 | Reject | Crowd count must be a whole number. | Pass |
| Missing name | , 25 | Reject | Shuttle stop name cannot be empty. | Pass |
| Incorrect format | Library 25 | Reject | Use the format: stop name, crowd count. | Pass |
| Above maximum count | Library, 10001 | Reject | Crowd count cannot exceed 10,000. | Pass |
| Maximum valid count | Library, 10000; Residence, 25 | Accept and rank Library first | Correct ranking and recommendation | Pass |
| Maximum stops | Stop 1 to Stop 20, counts 5 to 100 | Accept 20; rank descending | Stop 20 first, Stop 1 last; all 20 present | Pass |
| Too many stops | Add Stop 21, 105 | Reject | Please enter a maximum of 20 shuttle stops. | Pass |

### Navigation checks

| Action | Expected | Observed |
| --- | --- | --- |
| Next Step | Step 1 to 2 | Pass |
| Previous Step | Step 2 to 1 | Pass |
| Final Result | Jump to step 17 | Pass |
| Next Step at last frame | Stay at step 17 | Pass |
| Reset | Return to original list | Pass |

Repeated Previous Step at the first frame was not separately confirmed. Render deployment testing is pending.

### Additional evidence

![Invalid input](screenshots/invalid_input.png)

[Equal counts](screenshots/test_equal_crowd_counts.png) · [All zero](screenshots/test_zero_crowd_counts.png) · [Single stop](screenshots/test_single_stop.png) · [Reverse order](screenshots/test_reverse_sorted.png) · [Decimal](screenshots/test_decimal_count.png) · [Missing name](screenshots/test_missing_name.png) · [Incorrect format](screenshots/test_incorrect_format.png) · [Above maximum](screenshots/test_maximum_count.png) · [Maximum valid count](screenshots/test_maximum_valid_count.png) · [20 stops part 1](screenshots/test_maximum_stops_part1.png) · [20 stops part 2](screenshots/test_maximum_stops_part2.png) · [21 stops](screenshots/test_exceed_maximum_stops.png)

## Author

Adaeze Obi
