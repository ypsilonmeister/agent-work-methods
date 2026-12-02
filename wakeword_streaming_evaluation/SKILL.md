---
name: wakeword_streaming_evaluation
description: |
  Evaluate wakeword (hotword) models through the live streaming daemon path rather than offline helpers, pad short clips with silence before scoring, and measure false alarms per hour on real room audio at the operating threshold. Use when choosing a wakeword model or tuning its threshold.
---

# Wakeword Streaming Evaluation

## Evaluate through the daemon path, not offline helpers

- Run every candidate model through the same streaming code, frame size and threshold the live daemon uses, because an offline helper and a clip scoring call can disagree sharply on the same audio.

- Append a few seconds of silence after each short test clip before scoring it, because streaming feature windows lag the end of the audio and a clip that ends early can score as a miss for timing alone.

- Report which path produced each number, and discard any verdict that rests only on an offline window evaluation or a single clip score.

## Measure false alarms per hour on real room audio

- Score long stretches of ordinary conversation and played media through the streaming path and report false detections per hour at the operating threshold, not just detection rate on positive clips.

- Treat a model that looks accurate offline but fires many times per hour in a real room as failing, because a wakeword lives or dies on its false alarm rate during normal speech.

- Keep the threshold, frame setting and test audio named beside each result, so two model versions are only compared on identical conditions.

## Build negatives without teaching away the caller

- Draw hard negatives from real conversation recorded in the room, and exclude any segment that might contain a genuine call before training on it.

- Watch for the callers own normal voice inside the negative set, because training on it can teach the model to suppress the very person who will call it, and check each target phrase against that persons real calls after every retrain.

- Label held out results as optimistic whenever the held clips sit close in time to the training clips, and let days of live room measurement settle the verdict instead.

## Stage the live rollout

- Gate detection while the device is playing its own response and for a cooldown after playback, because the microphone hears the speaker and the detector can fire on its own voice.

- Start a new model in a logging or silent mode beside the current one, compare detection counts over the same real room hours, and only then let it trigger actions.

- Save the clips behind disputed detections and real calls, state plainly whether a call was caught, missed or buried in false alarms, and keep measuring after promotion rather than closing the question at the first good test.

## Finding tools and references

- Check the agent's available tools, installed skills, and official documentation for the task.
- If the task requires an integration and none is available, look for a maintained API or MCP server and follow the host environment's setup instructions. If setup is unavailable, use the inputs and tools you have for the steps they support and report any checks you could not perform.

## Alternatives for better results

- Run two candidate models in parallel on the same live audio when you can, because a paired comparison removes the room, the day and the speaker as explanations for a difference.

- Add a separate verifier for the callers real voice only after the base detector false alarm rate is measured, because a verifier tuned on unmeasured input hides the base problem instead of fixing it.
