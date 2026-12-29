# 6. Testing and going live

A demo proves that the agent can work. Testing finds out when it does not.

## Who should test

Not the builder. They know what to say, and they say it clearly. Use the person who answers the phone today, someone who has never seen the project, and someone who will try to break it.

Call from at least three combinations of network and device: two mobile networks, plus a landline or internet phone. Include one call from a moving car or a busy street.

## The test calls

[templates/test-calls.csv](../templates/test-calls.csv) lists 20 calls with what to do and what counts as a pass. Record each one. A test is pass or fail; "mostly fine" is a fail with a note.

Run the whole set again whenever you change the prompt, the model, the voice or the fact sheet structure. Small changes break unrelated things.

## Break it on purpose

In a test environment, switch off each dependency in turn and call:

| Broken part | The caller should hear |
|---|---|
| Calendar | An apology, then an offer to take details |
| CRM | Nothing unusual, because it retries later |
| Transfer number not answering | A callback promise with a time |
| Language model | A recorded fallback, then a person or voicemail |
| The whole platform | Your carrier's forwarding to a real number |

The last one is most often skipped. Set the forwarding rule at the carrier, outside the platform that might be down.

## Go live in stages

| Stage | Calls the agent takes | Move on when |
|---|---|---|
| 1 | Staff test calls | All 20 pass |
| 2 | Overflow only, after four rings | Two good weeks |
| 3 | Overflow and after-hours | Two good weeks |
| 4 | All calls, staff able to step in | Two good weeks |

Write down what "good" means first. For example: fewer than 1 booking in 100 is wrong, no trigger was ignored, [p95 gap](https://hexpilotai.com/blog/ai-voice-agent-latency-budget) is under 1.5 s, and the disclosure played on every call. If a stage misses, stay there.

Many businesses stop at stage 3 on purpose. Staff answer in the day, the agent takes nights and peaks. That is a fine end state, and close to the hybrid set-up described in [AI receptionist or human answering service](https://hexpilotai.com/blog/ai-vs-human-answering-service).

## The first month

**Daily for two weeks:** read every transcript where the call was abandoned, transferred, or ended without an outcome.

**Weekly after that:** read a random sample of 20, plus all complaints. For each problem, decide which kind it is:

| Kind | Fix |
|---|---|
| Missing fact | Add to the fact sheet, raise the version |
| Misheard words | Add names and terms to the vocabulary list |
| Wrong handover | Rewrite the trigger |
| Right answer, awkward wording | Adjust the prompt, then rerun all tests |

**Numbers to watch**

- Outcome mix: booked, message, transferred, abandoned
- Transfers that nobody answered
- Failed calendar writes
- p95 response gap, with and without lookups
- Callbacks completed within the promised time

The last is a human number, and often the one that decides whether callers are happy.

## Sign-off

Use the [launch checklist](../templates/launch-checklist.md) and have someone other than the builder tick it. If you want to compare it with another version, we publish a longer [production release gate for AI receptionists](https://hexpilotai.com/blog/ai-receptionist-production-checklist), and US clinics should also read about [HIPAA duties for AI receptionists](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics).

Back to the [contents](../README.md#contents).
