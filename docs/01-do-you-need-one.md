# 1. Do you need an AI receptionist?

Decide with your own call log, not a vendor's average. This takes about an hour.

## Step 1: export one month of calls

Ask your phone provider for a call detail record covering a normal month. You need the start time, whether it was answered, and the caller's number. Most hosted phone systems export this as CSV.

## Step 2: clean it

Raw "missed" counts are too high. Remove:

- calls that ended in under five seconds (misdials and robocalls)
- known suppliers and staff numbers
- repeat attempts by the same number within an hour, counted as one caller
- callers you reached by phone within 30 minutes, because those were not lost

What is left is your **lost caller** count.

## Step 3: look at when they happen

Count lost callers by hour and by weekday.

| Pattern | Likely cause | Cheapest fix to try |
|---|---|---|
| Spike at opening time | One person doing check-in and phones | Second person for one hour |
| Lunch gap | No cover | Stagger breaks |
| Evenings and weekends | Nobody there | After-hours agent or answering service |
| Spread evenly all day | Too many calls for the team | Overflow agent, or more staff |
| Spike after a mailing or offer | Predictable burst | Plan staffing, or overflow agent |

The first two often need a rota change, not software. Trades with a night-time spike have a different problem, covered in [after-hours dispatch for HVAC, plumbing and roofing](https://hexpilotai.com/blog/after-hours-ai-dispatch-hvac-plumbing-roofing).

## Step 4: put a value on them

```
monthly value = lost callers
              x share who wanted to buy or book
              x share who would have booked if answered
              x average first-visit value
```

**Hypothetical example.** A dental practice has 120 lost callers a month. Listening to voicemails suggests half wanted an appointment. The front desk normally books 6 in 10 such callers. A first visit is worth 80.

120 x 0.5 x 0.6 x 80 = **2,880 a month**

Then run it again with pessimistic inputs, for example 0.3 and 0.4. If the answer is still well above the running cost, the case is solid. If it only works with the optimistic numbers, wait. Here is the same sum [worked through for a clinic in rupees](https://hexpilotai.com/blog/missed-calls-cost-clinics-ai-receptionist).

## Step 5: compare the options fairly

| Option | Strong at | Weak at |
|---|---|---|
| Voicemail plus callback rule | Very low volume | Callers who will not leave a message |
| Extra staff hours | Complex or emotional calls, walk-ins | Nights, sudden peaks |
| Human answering service | Empathy, odd requests | Cost per minute, access to your calendar |
| AI receptionist | Peaks, nights, routine bookings | Distress, negotiation, unusual cases |
| AI first, human backup | Mixed volume | Needs clear handover rules |

For published prices of human services next to AI, see this [comparison of AI and human answering services](https://hexpilotai.com/blog/ai-vs-human-answering-service).

## When the answer is no

- Most calls are long, emotional or high-stakes, such as crisis lines.
- Nobody on the team can own it. Unreviewed agents get worse as the business changes.
- Your missed enquiries arrive by form or chat, not phone. Then look at [answering new leads within a minute](https://hexpilotai.com/solutions/lead-capture-qualification) or [WhatsApp automation](https://hexpilotai.com/solutions/whatsapp-business-automation) first.
- Your calendar is on paper, or staff routinely ignore it. Fix that first, because an agent can only book into a calendar people trust.
- The rules for your sector forbid it, or you cannot get the contracts you need. US clinics, for instance, need a business associate agreement with each vendor that handles patient information ([HHS guidance](https://www.hhs.gov/hipaa/for-professionals/covered-entities/sample-business-associate-agreement-provisions/index.html)).

Next: [designing the call](02-designing-the-call.md).
