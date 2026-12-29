# Engineering repository outline

1. Define the problem, supported features, port widths, timing and reset contract.
2. Derive the theory and draw the datapath or state diagram in Mermaid.
3. Identify source, verification, commands, dependencies and tool versions.
4. State the independent reference, coverage, boundary cases and pass criteria.
5. Include the two simulation sections below for every simulated design. Keep the run log and reproduction commands alongside them.
6. Describe limitations, next experiments, interview questions, references and license.

Use rtl/ or src/ for implementation, tb/ or tests/ for checks, scripts/ for automation, results/ for measured evidence and build/ for ignored outputs. Include only populated directories.

## Simulation Results (Required)

State the expected behavior, inputs, units and pass criteria. Include the annotated reference for the test. Label any simulation data used in that reference and identify the independent check.

## Simulation Results (Observed)

Show a native screenshot of the same test. For digital traces, use GTKWave and save the signal layout. For analog simulations, use the simulator’s native plot. Identify the simulator, marker or measurement interval, and measured values. Compare them with the requirement and link the run log. Include commands to regenerate and inspect the trace.
