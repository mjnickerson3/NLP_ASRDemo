# NLP_ASRDemo

## Automatic Speech Recognition (ASR) Demo and Analysis

### Project Overview

This project demonstrates Automatic Speech Recognition (ASR) using OpenAI Whisper. The program loads a WAV audio file, processes the speech, and converts the spoken audio into text. 

---

## How the Program Works

1. Loads a pre-trained Whisper ASR model.
2. Reads a WAV audio file.
3. Sends the audio to the ASR system.
4. Receives the generated transcription.
5. Displays the transcription in the console.
6. Compares the results to the expected transcript.

---

## Console Ouput

<img width="975" height="198" alt="image" src="https://github.com/user-attachments/assets/c296395e-9804-439a-9b40-5b502272bae9" />

---

## Accuracy Evaluation

The ASR system correctly recognized every word in the audio clip. The generated transcription matched the reference transcript exactly. No substitutions, insertions, or deletions occurred during transcription.

The high accuracy was likely due to the short length of the recording, clear pronunciation, and minimal background noise.

---

## Reflection Questions

## What audio clip did you use?

I used a WAV audio file from a previous speech processing assignment. The recording contained a short sentence

## What was the correct transcript?

"Speech processing is interesting."

## What transcript did the ASR system produce?

"Speech processing is interesting."

## Was the output accurate? Why or why not?

The output was accurate. The ASR correctly recognized every word in the recording. The sentence was short and clearly spoken that didn’t contain unusual vocabulary. There wasn’t background noise and the microphone quality was good. 

## What types of errors did you notice?

I did not have any errors. There were no substitutions, insertions, or deletions. 

## What may have affected the results?

Any background noise, microphone quality, speaking speed, accent, and pronunciation could affect the performance of the ASR. In this case, the audio was clear and contained only a short sentence, which likely was why the transcription was accurate. 
