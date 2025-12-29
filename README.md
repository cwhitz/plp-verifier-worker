# inmate-verifier

Current stage: proof of concept of verifier worker (this repo).

## Problem statement

For the past few years, I have been volunteering with the Prisoner’s Literature Project in Berkeley, a great organization that works to send free books to incarcerated people across the country. Every shift, we read requests, assemble a handful of books that meet that request, and write a meaningful handwritten note for the prisoners. This is all meaningful work that is best done by a human hand. 

However, there is another step that is often necessary: verifying an inmate’s current location using online web lookup tools. Inmates are frequently shuffled between prisons, and in the time between sending us a letter and us getting back to them, they may move to a different prison, meaning the packet of books ends up not being delivered and resources are wasted. 

What if this process of verifying an inmates location could be automated? A few years ago, this would have involved building hundreds of different webscrapers and writing wrappers for countless APIs, but with LLMs, new, less brittle approaches are possible. This project designs around that strength of LLMs, particularly taking advantage of use-browser’s incredible open source capabilities.

Before we get to that, let’s consider some other aspects of the service that act as constraints:

- **Verification sources are fragmented** with federal, state, and local systems having wildly different UIs.
- Volunteers are **low-tech** and unlikely to use an app or a clunky web interface for verification.
- The system is **not always in use**, and shift times change too often to be regularly scheduled. However, the system can have some reasonable start-up latency.
- While this only works with publicly available information, the system should not store any inmate info or addresses.
- I am building this as a side project and if ever handed off to the organization, **costs need to remain low**.

---

## High-level solution

I am designing a **serverless, SMS-first system** centered around a single always-on *coordinator* Lambda, with additional worker components that are turned on via SMS by whitelisted numbers of shift leaders.

Key ideas:

- **SMS as the only UI** (via Twilio)
- **Manual “system on/off” control** via shift leaders with **pay-per-use compute** (AWS Lambda)
- **A smart approach to routing inmate verification requests to LLMs:**
    - Faux-API wrappers around federal inmate locators, plus the inmate locators for five most populous states (CA, FL, TX, NY, and PA, more to added). These are from use-browsers’s skills.
    - use-browser implementation for other states and county level.
- **Human-readable responses with screenshots of the record**

---