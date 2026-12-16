# Bitly

Design a URL shortener. A user submits a long URL and gets back a short link. Anyone who opens the short link is redirected to the original URL.

Fill this in out loud, then tighten it until you can re-read it in a few minutes before an interview. Decide the open questions below. Do not leave them as "it depends" with no choice.

Open questions to settle in Requirements:

- Who creates links: anonymous users, logged-in users, or both?
- Custom aliases, or generated codes only?
- Do links expire? Can the owner delete one?
- Do you count clicks? Is that on the redirect path or async?
- Read/write ratio and rough QPS you are designing for.

## Requirements

Functional (what the system does):

- A creator submits a long URL and receives a generated short link
- A creator submits a long URL plus a chosen alias and receives a short link that uses that alias
- A creator that picks alias thats already in use gets a rejection, and no link is stored
- A visitor opens short link and lands on original URL
- A creator sets an expiry. After that time, the short link no longer redirects
- Every generated url and alias must be unique

Non-functional (how well it must do it: latency, availability, durability, uniqueness):

- High Availabiilty for URL redirect
- High Consistency for generating unique short link
- Redirects in under 100 ms

Non-goals (what you will not build):

- User authentication and account management
- Analytics on link clicks

Scale assumptions (load you design for: QPS, read/write ratio, data size):

-

## API and data model

API:

-

Data model:

-

## Diagram or component list

-

## Bottlenecks, failure modes, and the tradeoff you would name first

Bottlenecks:

-

Failure modes:

-

First tradeoff:

-
