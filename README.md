# AI Receptionist Guide

How to plan, build, test and run a voice agent that answers a business's phone. This guide is for owners deciding whether they need one, and for developers who have a demo working and want it to survive real callers. It is vendor-neutral, and includes working code, a fact sheet template, a test script and a launch checklist.

Maintained by [HexPilot AI](https://hexpilotai.com), who build [AI receptionists for clinics, home services and other call-heavy businesses](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent).

## Start here

An AI receptionist is worth building when three things are true:

1. You miss calls you can count. Pull one month of call logs before anything else.
2. Most of those callers want something routine: a booking, opening hours, a price range, a message passed on.
3. A person is available for the rest. The agent needs somewhere to send urgent, sensitive and unusual calls.

If you miss five calls a month, a better voicemail message and a callback habit will do. If you miss a hundred, read on.

## Contents

| # | Guide | The question it answers |
|---|---|---|
| 1 | [Do you need one?](docs/01-do-you-need-one.md) | How many calls do we lose, and what are they worth? |
| 2 | [Designing the call](docs/02-designing-the-call.md) | What should it say, ask, refuse and hand over? |
| 3 | [Choosing a stack](docs/03-choosing-a-stack.md) | Hosted platform or our own pipeline, and what does a minute cost? |
| 4 | [Latency and turn-taking](docs/04-latency-and-turn-taking.md) | Why does it feel slow, and what do we fix first? |
| 5 | [Webhooks and bookings](docs/05-webhooks-and-bookings.md) | How do we avoid double bookings and lost records? |
| 6 | [Testing and going live](docs/06-testing-and-going-live.md) | When is it safe to let real callers in? |

**Copy and use**

| File | What it is |
|---|---|
| [Fact sheet](templates/fact-sheet.md) | The only facts the agent may state |
| [Launch checklist](templates/launch-checklist.md) | Tick every box before real calls |
| [Test calls](templates/test-calls.csv) | 20 scripted test calls with pass criteria |
| [Webhook handler](examples/webhook_handler.py) | Signature check and duplicate protection, standard-library Python |
| [Latency report](examples/latency_report.py) | p50 and p95 per stage from turn logs |

## How a call moves through the system

```mermaid
flowchart LR
  A[Caller] --> B[Carrier]
  B --> C[Voice agent]
  C --> D{What is needed?}
  D -->|Known fact| E[Answer from fact sheet]
  D -->|Booking| F[Check calendar, create slot]
  D -->|Urgent or sensitive| G[Transfer to a person]
  D -->|Unknown| H[Take details, promise callback]
  F --> I[Read back, then CRM and SMS]
  G -->|No answer| H
```

Two paths matter more than the rest: what happens when the agent does not know, and what happens when the person it transfers to does not pick up. Design those first.

## Seven rules worth keeping

1. **Facts live in a versioned document**, not scattered through a prompt.
2. **Anything that changes hourly is a lookup.** Never put availability in a prompt.
3. **"Booked" is only said after the calendar says so.**
4. **Every webhook will arrive twice.** Make the second one harmless.
5. **Judge speed by the bad turns** (p95), not the average.
6. **Say it is an AI, and say if you record,** before the caller shares anything.
7. **A named person reads transcripts every week.** Without this, quality drifts and nobody notices.

## Common mistakes

| Mistake | What callers experience | Better |
|---|---|---|
| Answering all calls from day one | Every unknown problem hits everyone | Overflow calls first, then after-hours, then all |
| Prompt contains the full price list | Slow replies, stale prices | Look prices up when asked |
| "Transfer when appropriate" | Random handovers | Written triggers, each with an action |
| Testing only from the office Wi-Fi | Fails on a weak mobile signal | At least three carriers and line types |
| No plan for an outage | Silence | Carrier forwarding to a person or voicemail |

## Further reading

- [What a missed call costs a clinic, with the maths](https://hexpilotai.com/blog/missed-calls-cost-clinics-ai-receptionist)
- [AI receptionist prices in the US, line by line](https://hexpilotai.com/blog/ai-receptionist-cost-us)
- [Per-minute voice agent costs in India, in rupees](https://hexpilotai.com/blog/ai-voice-agent-pricing-india)
- [Calls, WhatsApp and bookings at an Indian clinic front desk](https://hexpilotai.com/blog/clinic-front-desk-automation-india)
- [English and Spanish on one phone line](https://hexpilotai.com/blog/bilingual-spanish-ai-receptionist)
- [How to test a Hindi and Hinglish voice agent](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing)
- [Build or buy: three levels of voice agent](https://hexpilotai.com/blog/three-levels-ai-voice-agents-build-vs-buy)
- [Glossary of voice, messaging and compliance terms](https://hexpilotai.com/glossary)
- [LiveKit Agents documentation](https://docs.livekit.io/agents/) and [Pipecat documentation](https://docs.pipecat.ai/), the two main open-source frameworks
- [Vapi documentation](https://docs.vapi.ai/) and [Retell AI documentation](https://docs.retellai.com/), two hosted platforms

**By type of business:** [dental clinics](https://hexpilotai.com/industries/dental-clinics), [medical clinics](https://hexpilotai.com/industries/medical-clinics), [HVAC](https://hexpilotai.com/industries/hvac), [plumbing and roofing](https://hexpilotai.com/industries/plumbing-roofing), [law firms](https://hexpilotai.com/industries/law-firms), [real estate](https://hexpilotai.com/industries/real-estate), [restaurants](https://hexpilotai.com/industries/restaurants) and [salons](https://hexpilotai.com/industries/salons-spas).

## Contributing

Corrections are welcome, especially when a vendor changes a price or a default. Open an issue with a link to the source. Prices and vendor behaviour here were checked in November 2026.

## About

HexPilot AI is an automation agency based in India that works with teams worldwide. We wrote this from the checklists we use ourselves. Everything here can be done without us. If you would like help, [tell us about your phone line](https://hexpilotai.com/contact).

## Licence

Text and templates: CC BY 4.0. Code: MIT. See [LICENSE.md](LICENSE.md).
