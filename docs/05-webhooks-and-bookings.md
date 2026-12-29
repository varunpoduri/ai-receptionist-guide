# 5. Webhooks and bookings

The conversation is the visible half. The other half is making sure that what was agreed on the phone exists, once, in every system.

## Verify, store, reply, then work

Handle each event in this order:

1. **Verify the signature** against the raw request body. Parsing and re-serialising JSON changes the bytes and breaks the check.
2. **Reject old timestamps,** so a captured request cannot be replayed later.
3. **Store the event** with a unique key.
4. **Reply 200 straight away.**
5. **Process from a queue.**

Vendors differ on headers and algorithms. Follow their documents exactly: [Retell](https://docs.retellai.com/features/secure-webhook), [Vapi](https://docs.vapi.ai/server-url/server-authentication), [Twilio](https://www.twilio.com/docs/usage/webhooks/webhooks-security).

Slow replies cause duplicates. Retell, for example, [documents](https://docs.retellai.com/features/webhook-overview) a 10 second timeout with up to three retries. If your handler updates the CRM before it answers, a slow CRM becomes two bookings.

## Make duplicates harmless

Build a key from the event type and call ID, for example `call_ended:c_1042`, and let the database reject the second insert. A "have I seen this?" query followed by an insert is not safe, because two copies can arrive together and both see nothing.

The [example handler](../examples/webhook_handler.py) does this with SQLite and a primary key. Run its built-in tests with:

```bash
python examples/webhook_handler.py
```

It is a teaching example. It uses a generic HMAC scheme, so swap in your vendor's signature check before using it.

## One order for every booking

| Step | Action | If it fails |
|---|---|---|
| 1 | Query live availability | Offer a callback |
| 2 | Read back weekday, date, time, service | Correct and repeat |
| 3 | Create the calendar entry | Do not say "booked"; create a task |
| 4 | Tell the caller it is booked | |
| 5 | Update the CRM | Retry in the background |
| 6 | Send the text or email | Retry in the background |

The calendar is the record of truth. Steps 5 and 6 can be late without harming the caller. Step 3 cannot. If step 5 is where your process falls apart, the problem is usually the CRM itself, and [pipeline automation](https://hexpilotai.com/solutions/crm-pipeline-automation) is the place to start.

Two callers can want the same slot in the same minute. The check in step 1 does not reserve anything, so step 3 must be able to fail cleanly: "That one has just gone. I also have 11:15."

## Dates and times

- Store UTC plus the named time zone, such as `Europe/London`. An offset alone goes wrong when clocks change.
- Convert only when speaking or displaying.
- Always say the weekday with the date. Callers notice "Tuesday the 14th" when they expected Wednesday.
- Decide what "next Friday" means, and confirm the full date regardless.
- Reject impossible dates, and offer the nearest real one.

## What to keep, and for how long

| Record | Why | Suggested rule |
|---|---|---|
| Event keys | Block duplicates | Longer than the vendor's retry period; days, not minutes |
| Summary and outcome | Staff need it | As long as the customer record |
| Transcript | Reviewing quality | Set a limit, such as 90 days |
| Recording | Disputes, quality | Shortest period you can justify |
| Fact sheet version | Explains past answers | Keep with the summary |

The periods are starting points. Your sector's rules come first. In India that includes the DPDP Act, summarised in this [guide to TRAI, DLT and DPDP](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp).

Confirmation texts to US numbers need [A2P 10DLC registration](https://hexpilotai.com/blog/a2p-10dlc-sms-registration-ai-agents) first, or carriers may block them.

If you prefer a visual tool to code, this walkthrough builds an [n8n agent from webhook to booked slot](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow).

Next: [testing and going live](06-testing-and-going-live.md).
