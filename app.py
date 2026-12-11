
import os
import gradio as gr
from matplotlib.figure import Figure
from merge_sort import merge_sort


def validate_input(user_input):
    stops = []
    names = set()

    # check if the input is empty
    if not user_input.strip():
        raise ValueError("Please enter at least one shuttle stop.")

    lines = user_input.strip().splitlines()

    for line in lines:
        # ignore empty lines
        if not line.strip():
            continue

        # separate the stop name and crowd count
        parts = line.split(",")

        if len(parts) != 2:
            raise ValueError("Use the format: stop name, crowd count.")

        name = parts[0].strip()
        count = parts[1].strip()

        # check if the stop name is missing
        if not name:
            raise ValueError("Shuttle stop name cannot be empty.")

        # check for duplicate stop names
        if name.lower() in names:
            raise ValueError(f"Duplicate shuttle stop: {name}")

        # check if the crowd count is a whole number
        try:
            count = int(count)
        except ValueError:
            raise ValueError("Crowd count must be a whole number.")

        # check for negative crowd counts
        if count < 0:
            raise ValueError("Crowd count cannot be negative.")

        # check if the crowd count is too large
        if count > 10000:
            raise ValueError("Crowd count cannot exceed 10,000.")

        # add the valid shuttle stop
        stops.append((name, count))
        names.add(name.lower())

    # limit the number of stops to keep the visualisation readable
    if len(stops) > 20:
        raise ValueError("Please enter a maximum of 20 shuttle stops.")

    return stops


def create_chart(step, maximum_count):
    names = []
    counts = []

    # extract the names and crowd counts
    for name, count in step["stops"]:
        names.append(name)
        counts.append(count)

    # create the bar chart
    fig = Figure(figsize=(10, 5))
    ax = fig.add_subplot(111)

    bars = ax.bar(
        names,
        counts,
        color=step["colors"]
    )

    # add chart labels
    ax.set_title("Merge Sort Visualisation", fontsize=15)
    ax.set_xlabel("Shuttle Stops")
    ax.set_ylabel("Number of People Waiting")

    # keep the same scale throughout the simulation
    ax.set_ylim(0, max(1, maximum_count * 1.2))

    # display the crowd count above each bar
    for bar, count in zip(bars, counts):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(count),
            ha="center",
            va="bottom"
        )

    # improve chart readability
    ax.tick_params(axis="x", labelrotation=25)
    ax.grid(axis="y", linestyle="--", alpha=0.3)

    fig.tight_layout()

    return fig


def show_step(steps, index):
    # check if a simulation has been started
    if not steps:
        return None, "Click Rank Shuttle Stops to begin.", 0

    # prevent the index from going outside the list
    index = max(0, min(index, len(steps) - 1))

    current_step = steps[index]

    # find the maximum crowd count in the original data
    maximum_count = max(
        count for name, count in steps[0]["stops"]
    )

    chart = create_chart(current_step, maximum_count)

    explanation = (
        f"Step {index + 1} of {len(steps)}\n\n"
        f"{current_step['description']}"
    )

    return chart, explanation, index


def previous_step(steps, index):
    # move to the previous sorting step
    return show_step(steps, index - 1)


def next_step(steps, index):
    # move to the next sorting step
    return show_step(steps, index + 1)


def reset_steps(steps):
    # return to the original list
    return show_step(steps, 0)


def final_step(steps):
    # move directly to the final result
    return show_step(steps, len(steps) - 1)


def rank_stops(user_input):
    try:
        # validate the user's input
        stops = validate_input(user_input)

        # record the original unsorted list
        steps = [{
            "stops": stops.copy(),
            "colors": ["steelblue"] * len(stops),
            "description": "Original shuttle stop data before sorting."
        }]

        # sort the stops and record the sorting process
        ranked_stops = merge_sort(stops, steps)

        # record the final sorted list
        steps.append({
            "stops": ranked_stops.copy(),
            "colors": ["seagreen"] * len(ranked_stops),
            "description": (
                "Sorting complete! All shuttle stops are ranked "
                "from highest to lowest crowd count."
            )
        })

        # create the ranking table
        results = []

        for rank, (name, count) in enumerate(ranked_stops, 1):
            results.append([rank, name, count])

        # find the highest crowd count
        highest_count = ranked_stops[0][1]

        # identify all stops with the highest crowd count
        busiest_stops = []

        for name, count in ranked_stops:
            if count == highest_count:
                busiest_stops.append(name)

        # generate a recommendation
        if highest_count == 0:
            recommendation = (
                "No extra shuttle is needed because "
                "no one is waiting."
            )

        elif len(busiest_stops) > 1:
            recommendation = (
                f"{', '.join(busiest_stops)} are equally busy "
                f"with {highest_count} people waiting at each stop. "
                "Any of these stops could receive an extra shuttle."
            )

        else:
            recommendation = (
                f"Send an extra shuttle to {busiest_stops[0]}. "
                f"It has the highest crowd count of "
                f"{highest_count} people."
            )

        # display the first sorting step
        chart, explanation, index = show_step(steps, 0)

        return (
            results,
            recommendation,
            "Shuttle stops ranked successfully.",
            chart,
            explanation,
            steps,
            index
        )

    except ValueError as error:
        # clear the previous results if the input is invalid
        return [], "", str(error), None, "", [], 0


# example shuttle stop data
example_data = """Library, 25
Student Centre, 12
Residence, 40
Main Campus, 18
Sports Centre, 32"""


# create the graphical user interface
with gr.Blocks() as demo:

    gr.Markdown("# Campus Shuttle Stop Crowd Ranking")

    gr.Markdown(
        "This application uses Merge Sort to rank campus shuttle "
        "stops from the highest to the lowest crowd count."
    )

    user_input = gr.Textbox(
        label="Enter Shuttle Stop Data",
        value=example_data,
        lines=7,
        placeholder="Stop name, crowd count"
    )

    gr.Markdown(
        "Enter one shuttle stop per line using the format: "
        "**stop name, crowd count**. Enter up to 20 stops "
        "with crowd counts between 0 and 10,000."
    )

    rank_button = gr.Button(
        "Rank Shuttle Stops",
        variant="primary"
    )

    status_output = gr.Textbox(
        label="Status",
        interactive=False
    )

    gr.Markdown("## Merge Sort Visualisation")

    gr.Markdown(
        "Use the buttons below to explore how Merge Sort "
        "divides, compares and merges the shuttle stops. "
        "Intermediate charts show the current subgroup."
    )

    chart_output = gr.Plot(
        label="Crowd Count Visualisation"
    )

    gr.Markdown(
        "**Colour Guide:** "
        "🔵 Blue — original data or left half | "
        "🟣 Purple — right half | "
        "🟠 Orange — comparing | "
        "🟢 Green — merged"
    )

    explanation_output = gr.Textbox(
        label="Current Sorting Step",
        lines=3,
        interactive=False
    )

    with gr.Row():
        reset_button = gr.Button("Reset")
        previous_button = gr.Button("Previous Step")
        next_button = gr.Button(
            "Next Step",
            variant="primary"
        )
        final_button = gr.Button("Final Result")

    gr.Markdown("## Final Shuttle Stop Ranking")

    ranking_table = gr.Dataframe(
        headers=["Rank", "Shuttle Stop", "Crowd Count"],
        datatype=["number", "str", "number"],
        label="Shuttle Stop Ranking",
        interactive=False
    )

    recommendation_output = gr.Textbox(
        label="Recommendation",
        lines=3,
        interactive=False
    )

    # store the sorting steps and current position
    steps_state = gr.State([])
    index_state = gr.State(0)

    # connect the rank button
    rank_button.click(
        fn=rank_stops,
        inputs=user_input,
        outputs=[
            ranking_table,
            recommendation_output,
            status_output,
            chart_output,
            explanation_output,
            steps_state,
            index_state
        ]
    )

    # connect the previous step button
    previous_button.click(
        fn=previous_step,
        inputs=[steps_state, index_state],
        outputs=[
            chart_output,
            explanation_output,
            index_state
        ]
    )

    # connect the next step button
    next_button.click(
        fn=next_step,
        inputs=[steps_state, index_state],
        outputs=[
            chart_output,
            explanation_output,
            index_state
        ]
    )

    # connect the reset button
    reset_button.click(
        fn=reset_steps,
        inputs=steps_state,
        outputs=[
            chart_output,
            explanation_output,
            index_state
        ]
    )

    # connect the final result button
    final_button.click(
        fn=final_step,
        inputs=steps_state,
        outputs=[
            chart_output,
            explanation_output,
            index_state
        ]
    )


# launch the application locally or on Render
if __name__ == "__main__":
    if os.environ.get("PORT"):
        demo.launch(
            server_name="0.0.0.0",
            server_port=int(os.environ["PORT"])
        )
    else:
        demo.launch(inbrowser=True)
