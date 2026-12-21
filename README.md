# Awesome AWS Quick Flows

**<!-- n-flows:start -->15<!-- n-flows:end --> ready-to-use flows for AWS Quick.** A flow is a job Quick does for you the same way every time: chase overdue invoices, prepare for a customer meeting, check next week's calendar for clashes. Copy a description, paste it into Quick, and Quick builds the flow for you.

**<!-- n-reads:start -->11<!-- n-reads:end --> of them only read.** They look at your mail, calendar, documents or numbers and give you the result. **The other <!-- n-writes:start -->4<!-- n-writes:end --> can send a message or add a task or ticket**, and each one stops first, shows you exactly what it is about to do, and waits for your yes.

> **Rolling AWS Quick out at work?** [The AWS Quick Deployment Kit, $97](https://store.kesslernity.com/l/aws-quick-deployment-kit?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=first_screen_paid): a 90-day plan, the governance checklist and the cost math, paid once.
>
> **Free AI tips for work, every Tuesday:** the [AI at Work](https://newsletter.kesslernity.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=hero) newsletter, a four minute read.
>
> **All four free AWS Quick libraries:** [Skills](https://github.com/kesslernity/awesome-aws-quick-skills) · [Agents](https://github.com/kesslernity/awesome-aws-quick-agents) · [Prompts](https://github.com/kesslernity/awesome-aws-quick-prompts) · **Flows** (this page)

## How to use a flow

1. **Pick a flow** from the list below and open it.
2. **Copy the text in the grey box.** In AWS Quick, choose **Customize**, then **Flows**, then **Create**, and paste it into the chat. Replace the words in CAPITALS with your own details.
3. **Check the steps Quick shows you.** Every description asks Quick to list its steps before it builds anything. Make sure they match what you expect.
4. **Try it once, then publish it.** Run it on a small example and read the result. When it looks right, choose **Publish**. You can then share it with your team, or ask Quick to run the weekly ones every week.

Each flow also has a short "Before you run it" note. It takes ten seconds to read and saves a wasted first try.

## The flows

<!-- list:start -->
### Your own week

- [Prepare for a one to one](flows/my-work/one-to-one-prep.md): Gather what you owe a colleague, what they asked you recently and what is still open between you, as a one page brief before you meet. *Only reads.*
- [Check your week ahead for clashes](flows/my-work/week-ahead-check.md): Look at next week's calendar for double bookings, meetings with no agenda and lost focus time, and suggest changes for you to make. *Only reads. Can run every week.*

### Money, invoices and renewals

- [Explain a budget variance](flows/finance/budget-variance-notes.md): Draft the commentary behind a budget variance from the figures you give and the discussion in your mail and documents, without producing any new number. *Only reads.*
- [Match a card statement to receipts](flows/finance/expense-statement-match.md): Match each line on a card statement to a receipt, and list what is missing, duplicated or does not match. *Only reads.*
- [Chase overdue customer invoices](flows/finance/overdue-invoice-reminders.md): Turn your overdue invoice list into one polite reminder per customer, show you each one, and send only the ones you approve. *Shows you first and acts only on your yes.*
- [Watch for contract and subscription renewals](flows/finance/renewal-watch.md): Find renewal notices, auto renewals and notice periods in your mail and documents, and list what renews in the next 90 days. *Only reads. Can run every week.*

### People and new joiners

- [Plan a new joiner's first two weeks](flows/people/new-joiner-plan.md): Build a dated plan for someone's first two weeks from the team's own documents: who to meet, what to read and what to have done. *Only reads.*

### Projects

- [Weekly report on open questions and requests](flows/projects/rfi-ageing-report.md): Read your request for information or query log and report what is open, how long each has waited and what each one is holding up. *Only reads. Can run every week.*
- [Break a project into tasks and add them to your tracker](flows/projects/task-breakdown-to-tracker.md): Split a goal into owned tasks, each with a due date and a clear finish line, then add the ones you approve to your task tracker. *Shows you first and acts only on your yes.*

### IT and operations

- [Build an incident timeline](flows/it-ops/incident-timeline.md): Turn the messages and notes around an incident into a dated timeline with open questions and who owns each one. *Only reads.*
- [Turn a problem report into a ticket](flows/it-ops/problem-report-to-ticket.md): Turn a messy problem report into a clear ticket, check for an existing one first, and create it only after you approve. *Shows you first and acts only on your yes.*

### Customers

- [Brief before a customer meeting](flows/customers/account-meeting-brief.md): Pull together what is happening with one customer from your mail, meetings and files into a one page brief before you meet them. *Only reads.*
- [Answer a customer question from your documents](flows/customers/customer-answer-with-approval.md): Draft an answer to a customer question using only your team's documents, show it to you, and send it only if you approve. *Shows you first and acts only on your yes.*

### Updates and news

- [Weekly watch on competitors](flows/updates/competitor-watch.md): Check a short list of competitors on the web each week and report only what materially changed, staying quiet when nothing did. *Only reads. Can run every week.*
- [Draft a leadership update](flows/updates/leadership-update-draft.md): Draft your weekly or monthly update in a fixed structure from the period's mail, documents and numbers, with facts and opinions kept apart. *Only reads.*
<!-- list:end -->

## Three things to know before your first run

- **A test run is a real run.** If a flow can send a message, trying it out can send that message. The flows that change something tell you how to try them safely, usually by sending to yourself first.
- **A flow sees what you see.** It runs as you, with your access. It cannot open anything you cannot open.
- **The flows that can run every week only read.** The <!-- n-weekly:start -->4<!-- n-weekly:end --> weekly flows here never send or change anything. Their result goes to your Feed in Quick.

## Videos

**[Watch the AWS Quick playlist on YouTube](https://www.youtube.com/playlist?list=PLXC7umP7uZ9M)**

Short videos on AWS Quick, under four minutes each. Start with [AWS Quick, explained](https://youtu.be/66Pr2JJ4qv4): what it is, who it's for and what it costs. New videos join the playlist as they come out.

## Use it from your AI tool

This library and the other ten free Kesslernity libraries (1,298 Copilot and AWS Quick prompts, agents, skills and flows) can be searched from your AI tool through a free MCP server at `https://mcp.kesslernity.dev/mcp`. No account, no key, and it only reads.

- **Claude Code:** `claude mcp add --transport http kesslernity https://mcp.kesslernity.dev/mcp`
- **Claude:** Customize > Connectors > Add custom connector, then paste the address.
- **AWS Quick (Enterprise):** Customize > Connectors > Create > Cloud connector > Model Context Protocol (MCP). Paste the address as the MCP server endpoint. It needs no authentication.

Then ask for a job in your own words, like "an AWS Quick skill to triage my inbox". Questions about rolling AWS Quick out, governance or cost also bring up The AWS Quick Deployment Kit ($97), a paid product.

## The AWS Quick set

Four free libraries for AWS Quick, from the same author:

- [Skills](https://github.com/kesslernity/awesome-aws-quick-skills): add one once, then ask for the job in your own words.
- [Agents](https://github.com/kesslernity/awesome-aws-quick-agents): paste one in; each does one job and returns a draft.
- [Prompts](https://github.com/kesslernity/awesome-aws-quick-prompts): copy one into Chat, Research, Spaces, Quick Sight or Flows.
- **Flows** (this page): a job Quick does the same way every time.

**Newsletter:** [AI at Work](https://newsletter.kesslernity.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=aws_quick_set) is free and comes out every Tuesday. The [18 December issue](https://newsletter.kesslernity.com/p/free-for-aws-quick-136-skills-101-agents-30-prompts-15-flows-and-a-short-video-series?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=aws_quick_set) covers all four libraries.

**Rolling AWS Quick out at work?** [The AWS Quick Deployment Kit, $97](https://store.kesslernity.com/l/aws-quick-deployment-kit?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=aws_quick_set) gives you a 90-day plan, the governance checklist and the cost math, paid once. Training others or reselling? [The Trainer & Reseller Licence, $997](https://store.kesslernity.com/l/aws-quick-deployment-kit-trainer?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=aws_quick_set_trainer). Both are paid products with their own terms.

## More from the same author

- **New to AI at work?** [AI Quick Start Essentials](https://trainings.kesslernity.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=hero) is a free 35 minute course on using AI well and safely.
- **Comparing AI tools?** [AI Seat Index](https://aiseatindex.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_flows&utm_content=free_tools) lists what each enterprise AI seat costs and what comes with it, each price sourced and dated.
- [23 Cowork bots for Microsoft 365 Copilot](https://github.com/kesslernity/awesome-copilot-cowork-bots), the same idea for Copilot Cowork
- [601 prompts for Microsoft 365 Copilot](https://github.com/kesslernity/awesome-microsoft-copilot-prompts)

Not affiliated with, or endorsed by, Amazon Web Services.

Want to add a flow? See [CONTRIBUTING.md](CONTRIBUTING.md).

Licence: [CC BY-SA 4.0](LICENSE). Copyright (c) 2026 Mathieu Kessler.
