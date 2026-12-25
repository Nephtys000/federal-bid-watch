# Federal Bid Watch

Triage US federal solicitations with a text-only agent skill. Flag shortened response windows, distinguish removed notices from confirmed cancellations and check time zones before routing an opportunity to a proposal team.

## Free n8n workflow

[Download the review queue](https://raw.githubusercontent.com/Nephtys000/federal-bid-watch/main/bidwindow-review.json) or [inspect the JSON](bidwindow-review.json). Import it into n8n and click **Execute workflow**. No API credentials, subscriptions or outbound calls are needed for the example. Tested on n8n 2.50.20.

Open **Summarize review workload** for counts and urgent IDs. Download **bid-review.csv** from the final node. EX-1 should come first with a deadline 120 minutes earlier, followed by EX-3, EX-4 and EX-2. EX-5 is unchanged and omitted. Conflicting versions require manual review. If every row is unchanged, there is no file.

For your own data, replace **Fictional bids** with a report containing a rows array or one dataset item per notice. To get fresh data, [run BidWindow on Apify](https://apify.com/illyria/bidwindow-sam-gov-bid-tracker?utm_source=github&utm_medium=workflow). We earn revenue on optional paid runs. Check pricing below before starting. The workflow never starts paid runs itself.

## Try it without an account

Read [SKILL.md](SKILL.md) and give a compatible assistant the [fictional change report](example.json). Ask it to use the export only and rank bids by deadline risk. The example uses fabricated identifiers and dates.

- EX-1 is due two hours earlier after converting the old UTC offset.
- EX-2 disappeared from the extract. Its cancellation is unconfirmed.
- EX-3 is a newly qualifying notice. Check the original solicitation before deciding to bid.

## Offline automation

[Rank deadlines with Python](AUTOMATION.md) using an optional standalone script. It accepts a supplied export and needs no credentials.

## Install

Review the skill first. With the Skills CLI in a project directory, run the following command and choose your assistant.

    npx skills add Nephtys000/federal-bid-watch --skill federal-bid-watch

Alternatively copy SKILL.md into a skill folder named federal-bid-watch in a compatible client. No scripts, account or API key are needed for offline triage. Your assistant may process supplied documents remotely, so use only data you are authorized to share.

## Optional current monitoring

The publisher also operates [BidWindow on Apify](https://apify.com/illyria/bidwindow-sam-gov-bid-tracker) and earns revenue on paid reports. An authorized live run sends one NAICS code to Apify. Check the current listing before spending. At publication, the first nonempty report and changed reports cost $0.49 per code, including removals. Same-extract, unchanged and initial empty reports have no report fee. Scheduled runs require separate authorization.

Use the [free historical NAICS finder](https://bidwindow-finder.impressivelyric512.chatgpt.site/) to choose an industry or see the [MCP guide](https://bidwindow-finder.impressivelyric512.chatgpt.site/agents/). Live tracking uses per-account state in Apify's bidwindow-sam-v1 store and bidwindow-reports-v1 queue. The skill itself stores no credentials.

This project is independent of the US government. Verify eligibility, active status, attachments and submission instructions on [SAM.gov](https://sam.gov/opportunities). Attachment-only changes are outside the tracker.

## License

MIT for the files here. External services have their own pricing and terms.
