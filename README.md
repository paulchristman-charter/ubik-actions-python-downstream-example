# Kinetic Energy Analysis (Python)

This is a Ubik model that performs statistical analysis on kinetic energy using Monte Carlo simulations. It takes kinetic energy and mass as inputs and runs computationally intensive simulations that take at least 3 minutes to complete.

## Structure

- `ubik-model.json` - Defines the model inputs/outputs and metadata
- `model.py` - Python script that performs the Monte Carlo simulations
- `requirements.txt` - Python dependencies (numpy, scipy)
- `Dockerfile` - Container definition for running the model

## How It Works

1. Windmill reads the `ubik-model.json` to understand model parameters
2. Ubik passes input values via `/ubik/inputs.json`
3. The Docker container runs `model.py`
4. The script performs 10 million Monte Carlo simulations with:
   - Random perturbations around derived velocity
   - Energy conservation analysis
   - Statistical testing (chi-square)
5. Results are written to `/ubik/out`
6. Windmill reads the outputs and updates Ubik properties

## Local Testing

```bash
# Build the Docker image
docker build -t kinetic-energy-analysis-python .

# Create test inputs
echo '{"kinetic_energy": 125, "mass": 10}' > /tmp/inputs.json

# Run the container (takes 3+ minutes)
docker run -v /tmp/inputs.json:/ubik/inputs.json -v /tmp:/ubik kinetic-energy-analysis-python

# Check outputs
cat /tmp/out
```

## Expected Output

For inputs `kinetic_energy=125 J` and `mass=10 kg`:

```json
{
  "analysis_result": 1098.2345
}
```

The analysis result is a composite score based on:
- Energy conservation accuracy across simulations
- Statistical distribution analysis
- Chi-square test results

## Performance

Runtime: Approximately 3-4 minutes
Simulations: 10,000,000 Monte Carlo iterations
Memory: ~500MB peak usage
