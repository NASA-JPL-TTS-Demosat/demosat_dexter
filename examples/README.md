# Demosat Dexter Examples

This directory contains example scripts demonstrating how to use Demosat Dexter and Demosat Dante together for automated spacecraft telemetry analysis.

## Examples

### demo_workflow.py

A complete end-to-end workflow demonstrating:

1. **Data Loading**: Creating sample EHA (telemetry) and EVR (event log) data
2. **Data Derivation**: Using DemosatDante to derive LAD (Latest Available Data) channel values
3. **Data Disposition**: Using DemosatDexter to check telemetry against expected values and apply disposition rules
4. **Results Display**: Showing which checks passed or failed

#### Running the Demo

```bash
cd demosat_dexter/examples
python demo_workflow.py
```

#### What It Does

The workflow simulates a typical operations scenario:

- **Dante** derives the latest values from incoming telemetry streams
- **Dexter** compares those values against pre-defined expectations/requirements
- Dispositions are automatically generated with pass/fail verdicts and explanatory messages

This automation allows operators to quickly identify off-nominal conditions without manually checking every channel value.

## Understanding the Components

### DemosatDante
- **Purpose**: Data derivation and transformation
- **Key Method**: `derive()` - populates Expected LAD with actual values from EHA
- **Input**: Raw EHA channel values
- **Output**: Derived LAD values in Expected LAD container

### DemosatDexter
- **Purpose**: Data disposition (pass/fail checking)
- **Key Method**: `disposition()` - applies all disposition rules
- **Input**: LAD channel values and EVRs
- **Output**: Disposition objects attached to data items with headlines and messages

### Disposition Rules

Rules are defined in CSV files located in:
- `src/demosat_dexter/dispositioners/support_files/eha_autodispositions.csv`
- `src/demosat_dexter/dispositioners/support_files/evr_autodispositions.csv`

These CSVs define:
- Which channels/EVRs to check
- Expected values or conditions
- Messages to display on pass/fail

## Next Steps

To customize for your mission:
1. Modify the CSV rule files in `support_files/`
2. Add your own EHA channels and expected values
3. Add your own EVR names and disposition logic
4. Extend with custom derivers or dispositioners as needed
