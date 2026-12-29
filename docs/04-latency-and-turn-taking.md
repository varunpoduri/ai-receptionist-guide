# 4. Latency and turn-taking

People forgive an odd phrase. They do not forgive silence. When a reply takes too long, the caller says "hello?", the agent stops to listen, and both sides lose their place. Terms such as endpointing and barge-in are defined in our [voice AI glossary](https://hexpilotai.com/glossary).

## What to measure

**Response gap:** from the caller's last sound to the agent's first sound, as heard on the phone.

Reasonable engineering targets:

| Measure | Target |
|---|---|
| p50 (typical turn) | 800 ms to 1 s |
| p95 (1 turn in 20 is worse) | Under 1.5 s |
| Agent stops after being interrupted | 200 to 300 ms |

These are practical targets, not research findings. For contrast, a [study of ten languages](https://www.pnas.org/doi/10.1073/pnas.0903616106) found an average gap of about 200 ms between people. No phone agent matches that reliably.

## Where the time goes

| Stage | Budget in a 1 s turn | Usual problem |
|---|---|---|
| Deciding the caller has finished | 200 to 350 ms | Fixed silence timer set too long |
| Final transcript | 50 to 150 ms | Not streaming |
| Model's first token | 250 to 400 ms | Long prompt, oversized model |
| First audio of the voice | 90 to 200 ms | Waiting for the full sentence |
| Network and carrier | 100 to 200 ms | Services spread across regions |

A fuller breakdown with vendor defaults is in this [millisecond budget for voice agents](https://hexpilotai.com/blog/ai-voice-agent-latency-budget).

## Measure it yourself

Log one JSON object per turn, with timestamps in milliseconds from a single clock:

```json
{"call_id":"c1","turn":3,"tool":false,"speech_end":1000,"turn_end":1290,"stt_final":1350,"llm_first":1680,"tts_first":1800,"audio_out":1845}
```

Then run the [latency report](../examples/latency_report.py):

```bash
python examples/latency_report.py turns.jsonl
```

It prints p50 and p95 for each stage and separates turns that used a tool, because a calendar lookup has its own, slower pattern. Run it with no file to see sample output.

Logs miss the phone network. Once a week, take a stereo recording and measure a few gaps by eye in an audio editor. The difference between that and your logs is the carrier's share.

## Fix things in this order

1. **Turn detection.** It is a setting, not a migration. Switch on semantic detection if your platform offers it. [Vapi](https://docs.vapi.ai/customization/speech-configuration) and [LiveKit](https://docs.livekit.io/agents/logic/turns/) both document their defaults.
2. **Prompt length.** Move price lists and branch details into lookups.
3. **Model size.** Confirming a name does not need the largest model.
4. **Region.** Put every service near the carrier, and the carrier near the callers. For callers in India this is tied to [which carrier can give you a local number](https://hexpilotai.com/blog/indian-phone-numbers-ai-voice-agents-exotel-plivo).
5. **Streaming.** Check that every stage streams. One that does not will hide the gains from the rest.

Change one thing at a time and compare p95 on a few hundred turns. Small samples make p95 jump around.

## Covering slow lookups

Some lookups take two seconds and always will. Start the lookup and speak at the same moment: "Let me look at Thursday." Keep it honest and short, and vary the wording. If it passes about four seconds, say so again. If it fails, move to the callback path.

## Interruptions

- Stop speaking quickly when the caller speaks.
- Do not stop for "mm-hm" or a cough. If your platform allows it, require a minimum number of words.
- After an interruption, keep only what the caller actually heard in the conversation history. Otherwise the agent believes it has already given information that was cut off.
- Test on speakerphone, where the agent can hear itself and interrupt its own sentence.

## The trade-off nobody avoids

Faster turn detection means more interruptions. Someone reading out a card or booking number pauses between groups of digits, and an eager agent will jump in. Use longer waits for number-taking steps and shorter ones for yes-or-no steps.

How much of this you can adjust depends on your platform. The [Vapi, Retell and LiveKit comparison](https://hexpilotai.com/blog/vapi-vs-retell-vs-self-hosted-voice-stack) lists which settings each one exposes.

Next: [webhooks and bookings](05-webhooks-and-bookings.md).
