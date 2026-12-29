# 2. Designing the call

Write the call on paper before you open any platform. Four documents are enough: a greeting, a fact sheet, a list of jobs and a list of handover triggers.

## The greeting

It has three tasks: name the business, say it is an AI, and say the call is recorded if it is. Do all three before the caller gives any personal detail.

> "Hello, Northside Dental. I'm the practice's AI assistant, and calls are recorded. How can I help?"

Keep it under seven seconds. Long greetings make people talk over the agent, and the disclosure is what gets lost.

Disclosure is also law in some places. The EU AI Act's transparency duties ([Article 50](https://artificialintelligenceact.eu/article/50/)) cover telling people they are dealing with an AI system, and California's [Penal Code section 632](https://law.justia.com/codes/california/code-pen/part-1/title-15/chapter-1-5/section-632/) requires every party's consent to record a confidential call. This is general information, not legal advice.

## The fact sheet

List everything the agent may state, and treat anything missing as unknown. Use the [fact sheet template](../templates/fact-sheet.md).

Split information by how often it changes:

| Changes | Example | Where it belongs |
|---|---|---|
| Rarely | Address, parking, services | Fact sheet |
| Monthly | Price ranges, holiday hours | Fact sheet with an expiry date |
| Hourly | Free slots, order status | Live lookup |
| Per caller | Existing bookings | Live lookup after an identity check |

If you have several branches, give each its own section. A single "Saturday 9 to 1" line shared by two sites is a wrong answer waiting to happen.

## The jobs

Give the agent a short list of jobs, and define each one by what must be true at the end.

**Job: new booking**

| Field | Required | How to confirm |
|---|---|---|
| Name | Yes | Ask for spelling only if unsure |
| Callback number | Yes | Read back in groups of digits |
| Service | Yes | Must match a service on the fact sheet |
| Date and time | Yes | Read back weekday, date and time |
| New or existing customer | Yes | Accept the caller's word |
| Reason for visit | Optional | One sentence, no follow-up questions |

Ask one question at a time. Callers answer the last thing they heard, so "What's your name, number and which day suits you?" usually returns one answer out of three.

Other common jobs: change or cancel a booking, answer a question, take a message, pass on an urgent call. Start with two or three. The right jobs differ by trade: a [dental practice](https://hexpilotai.com/industries/dental-clinics) needs recalls and emergencies, while a [law firm's intake](https://hexpilotai.com/blog/law-firm-ai-intake-qualify-book-consults) needs conflict-check details and deadlines.

## Handover triggers

A trigger is something you can detect, joined to something you do. "Use judgement" is neither.

| Trigger | Action | If nobody answers |
|---|---|---|
| Caller asks for a person a second time | Transfer | Callback task with a promised time |
| Words that suggest danger to life | Emergency wording, then stop | Same wording, never a queue |
| Two failed attempts to understand | Apologise, transfer | Take number, callback task |
| Complaint | Take details without arguing | High-priority callback task |
| Booking system error | Stop booking, take details | Callback task with transcript |

Decide who owns callback tasks at each hour of the week. An unowned task is a missed call with extra steps.

## Things the agent must not do

- Give clinical, legal or financial advice. Our notes on [front desks at medical clinics](https://hexpilotai.com/industries/medical-clinics) show where that line sits.
- Quote a price that is not on the sheet, or agree a discount.
- Reveal whether someone else is a customer or has a booking.
- Pretend to be human when asked.
- Treat the caller's number as proof of identity. Numbers are shared and can be spoofed.

That last point matters as soon as the agent greets people by name. This article on [remembering returning callers safely](https://hexpilotai.com/blog/ai-voice-agent-memory-returning-callers) covers what to store and what to verify.

## More than one language

If callers switch languages mid-sentence, test that exact behaviour. A model that is strong in English and strong in Spanish can still be poor at a sentence containing both. Write fact sheets in one language and let the agent translate, but have a native speaker check service names, addresses and numbers aloud. There are separate guides for [English and Spanish callers](https://hexpilotai.com/blog/bilingual-spanish-ai-receptionist) and for [testing Hindi and Hinglish](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing).

Next: [choosing a stack](03-choosing-a-stack.md).
