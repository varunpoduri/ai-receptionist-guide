# 3. Choosing a stack

Every phone agent chains the same parts: carrier, speech-to-text, language model, text-to-speech, and something that manages turns. You either rent the chain or assemble it.

## The two routes

| | Hosted platform | Open-source framework |
|---|---|---|
| Examples | Vapi, Retell AI | LiveKit Agents, Pipecat |
| First working call | Hours | Days |
| You maintain | Prompt, tools, webhooks | All of that, plus servers and upgrades |
| Control of data location | Limited to what the vendor offers | Yours, if you host it |
| Suits | One business, normal volume | High volume, strict data rules, unusual needs |

Default to hosted. Move only when you can name the limit you have hit. This article sets out [three levels of voice agent and when to move up](https://hexpilotai.com/blog/three-levels-ai-voice-agents-build-vs-buy).

## What a minute costs

A per-minute price is a sum of meters. These are public list prices in US dollars, checked in November 2026. They change often, so open the source before you budget.

| Meter | Example list price per minute | Source |
|---|---|---|
| Carrier, US local inbound | 0.0085 | [Twilio](https://www.twilio.com/en-us/voice/pricing/us) |
| Platform fee | 0.05 (Vapi), 0.055 (Retell) | [Vapi](https://vapi.ai/pricing), [Retell](https://www.retellai.com/pricing) |
| Speech-to-text | 0.0048 (Deepgram Nova-3 streaming) | [Deepgram](https://deepgram.com/pricing) |
| Language model | 0.0077 to 0.0452 (Vapi's estimates) | [Vapi](https://vapi.ai/pricing) |
| Voice | 0.015 (Retell standard voices) | [Retell](https://www.retellai.com/pricing) |

Three costs are easy to miss:

- **Transfers.** Passing a caller to staff usually opens a second, outbound call leg.
- **Compliance add-ons.** Vapi listed HIPAA support at 2,000 a month, while Retell offered a self-signed agreement at no extra fee.
- **Your time.** Reading transcripts and fixing the fact sheet is the real running cost at low volume.

### Worked example (hypothetical)

A clinic takes 700 calls a month averaging 2.5 minutes, so 1,750 minutes.

- At 0.09 a minute: 1,750 x 0.09 = 157.50
- At 0.14 a minute: 1,750 x 0.14 = 245.00
- Two hours a month of review at 25 an hour: 50.00

Budget about 210 to 300 a month, before the one-off build. Model choice moves the total far more than the carrier does. For fuller breakdowns, see [US costs next to a full-time hire](https://hexpilotai.com/blog/ai-receptionist-cost-us) and [Indian costs in rupees](https://hexpilotai.com/blog/ai-voice-agent-pricing-india).

## Five questions that settle it

1. **Must call data stay in a specific country or on your servers?** If yes, use a framework, or a vendor that will put the region in the contract.
2. **Do you handle health data in the US?** Shortlist only vendors that sign a [business associate agreement](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics).
3. **Is there an engineer who will be on call?** If not, use a hosted platform.
4. **Do you need local numbers in a country the platform does not cover?** Check this early. India is a common surprise, explained in this guide to [Indian phone numbers for voice agents](https://hexpilotai.com/blog/indian-phone-numbers-ai-voice-agents-exotel-plivo).
5. **Is the saving bigger than an engineer's time?** At 5,000 minutes a month, saving 0.05 a minute is worth 250. That does not pay for on-call.

For a feature-by-feature table, see [Vapi, Retell and self-hosted stacks compared](https://hexpilotai.com/blog/vapi-vs-retell-vs-self-hosted-voice-stack).

## Keep the exit open

Whatever you pick:

- Hold phone numbers in your own carrier account and connect over SIP.
- Keep prompts, tool definitions and test calls in your own Git repository.
- Put booking logic behind your own API, not inside a vendor's flow builder.
- Convert each vendor's events into one format of yours. The [webhook example](../examples/webhook_handler.py) shows the idea.

With those four in place, changing platform means rebuilding one configuration, not the whole system.

Next: [latency and turn-taking](04-latency-and-turn-taking.md).
