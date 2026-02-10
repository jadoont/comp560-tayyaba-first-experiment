# First Research Experiment: Roman Urdu → English Numbers

## Overview
For my first research experiment, I tested how a small character-level model can learn a simple translation-style mapping task, converting Roman Urdu number words(e.g., *chauda*, *atharah*) into their English equivalents (e.g., *fourteen*, *eighteen*). The goal was to understand how training duration and formatting choices affect learning behavior in a tiny model.

## Dataset & Setup
- Task: Roman Urdu → English number mapping  
- Model: character-level nanoGPT   
- Training: CPU only  
- Evaluation: qualitative sampling after training  
- Three experimental stages:
  1. **200 iterations (with delimiter `=>`)**
  2. **2000 iterations (with delimiter `=>`)**
  3. **2000 iterations (without delimiter)**

## Stage 1 — 200 iterations (with delimiter)

**Format:** roman_urdu => english 

**What I saw:**
At 200 iterations, the model understood the *structure* of the dataset (characters separated with delimiter), but it was still inaccurate. It generated partial words and wrong mappings, which makes sense given the small number of training steps.

**Screenshot (200 iters output):**  
<img width="704" height="792" alt="InitialRun_200iters" src="https://github.com/user-attachments/assets/e057f2c8-37d8-44b1-b399-4bf5718ef164" />


## Stage 2 — 2000 iterations (with delimiter)

**Format:** roman_urdu => english  

**What I saw:**
At 2000 iterations, the model improved dramatically. It produced accurate, cleaner pairs and frequently generated correct English number words. It still did make the mistake of leaving a one off character at the end of the mappings with no translation, but overall it clearly learned the mapping task much better than the 200-iter run.

**Screenshot (2000 iters output):**  
<img width="618" height="766" alt="2000iters" src="https://github.com/user-attachments/assets/4a57e508-4bd3-4fda-a3c6-3eac1b947060" />


## Stage 3 — 2000 iterations (No delimiter)

**Format:** roman_urdu english (removed =>)  

**What I changed:**
I removed the delimiter from dataset construction (so pairs were separated only by whitespace or newlines), regenerated the dataset, and retrained for the same number of iterations.

**What I saw:**
Removing the delimiter made outputs noticeably wrong. Even after 2000 iterations, the model struggled to keep a “input → output” boundary and mixed Roman Urdu fragments with English fragments. This suggests that for a tiny char-level model, an explicit separator like `=>` is a very helpful cue for learning structured mappings.

**Screenshot (without dilimeter, 2000 iters)**
<img width="491" height="614" alt="2000_withoutDelimiter" src="https://github.com/user-attachments/assets/064b905a-a216-42bb-89a2-07be6543176e" />


## Takeaways
- Training duration matters a lot: 200 iterations was not enough to learn the mappings, but 2000 iterations produced almost perfect results.
- Formatting matters: the delimiter strongly helped the model to learn in a more stable way.
