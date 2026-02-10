# First Research Experiment: Roman Urdu → English Numbers

This experiment explores whether a character-level language model can learn a simple translation mapping from Roman Urdu number words to English number words.

## Dataset
Synthetic character-level dataset generated via `prepare.py`.  
Each line contains a Roman Urdu number followed by its English equivalent.

Two variants were tested:
1. **With explicit delimiter (`=>`)**
2. **Without delimiter**

## Model
- nanoGPT (character-level)
- Trained on CPU
- Identical architecture and hyperparameters across runs

## Findings
The model trained with an explicit delimiter learned the input-output structure more reliably and produced cleaner samples.  
Removing the delimiter degraded structural consistency, suggesting that explicit separators help character-level models learn translation boundaries.

## Notes
This experiment serves as a minimal reproducible setup for later, more complex experiments.
