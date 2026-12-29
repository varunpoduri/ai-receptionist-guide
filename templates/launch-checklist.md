# AI receptionist launch checklist

Business: ____ Agent version: ____ Fact sheet version: ____ Checked by (not the builder): ____ Date: ____

## Facts

- [ ] The owner has read and approved the fact sheet
- [ ] Each branch has its own hours and address
- [ ] The agent declines services that are not on the sheet
- [ ] Unknown questions lead to a callback, not a guess
- [ ] Fact sheet version is saved with each call

## Handover

- [ ] Every trigger has an action and a fallback
- [ ] Someone owns callback tasks for every hour of the week
- [ ] Unanswered transfers return to the agent or create a task
- [ ] Emergency wording approved by the business

## Bookings

- [ ] Availability is always looked up live
- [ ] Weekday, date, time and service are read back
- [ ] "Booked" is said only after the calendar confirms
- [ ] A slot taken mid-call is handled politely
- [ ] Times are stored in UTC with a named time zone

## Systems

- [ ] Webhook signatures checked on the raw body
- [ ] The same event sent twice creates one record
- [ ] CRM and message failures retry in the background
- [ ] Carrier forwards to a person if the platform is down

## Privacy

- [ ] AI and recording are disclosed in the greeting
- [ ] Retention periods set for recordings and transcripts
- [ ] Vendor contracts signed where the law needs them
- [ ] The agent does not reveal other customers' details

## Tests

- [ ] All 20 test calls passed and recorded
- [ ] Tested on three or more networks and devices
- [ ] Each dependency switched off once in testing
- [ ] p95 response gap under 1.5 seconds

## After launch

- [ ] A named person reads transcripts each week
- [ ] Targets for the first stage are written down
- [ ] Staff know how to switch the agent off

---

Checklist from the AI Receptionist Guide by [HexPilot AI](https://hexpilotai.com). Licensed CC BY 4.0.
