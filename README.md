
# ChildAtCare



**Partner:** Babies Daycare · **Partner's role:** Director of Operations
**Team:** Daiana Ortiz · **Course:** CMP 464/343 Product 2 · **Last updated:** December 14, 2026
**Live demo:** 127.0.0.1:5000

---

## 1. About the Partner

*What do they do, who are their customers, and what are they trying to grow or improve?*

They run a daycare. The parents of the babies and toddlers are the customers. They are trying to improve their efficiency and organization.

---

## 2. Discovery Log

*One entry per conversation. Use the notes template from the Discovery Guide.*

### Conversation #1 · November 9th, 2026 · in-person · with Director of Operations
**Their goals:** Improve efficiency and organization when it comes to attendance
**How the work happens today:** The parents come in sign their kids name, time of arrival/ departure, date, who picked who up, and child temperature
**Pain points** (how often · what it costs): This is an everyday occurrence Monday-Friday and they have to buy the paper work. 
**Tools they use now:** Piece of paper
**What they've tried / wish existed:** They haven’t tired anything else
**Best quote:** "I need something easy and accessable"

### Conversation #2 · November 24th, 2026 · phone call · with Director of Operations
**Their device: ** Uncertain but they are looking into getting a tablet for this specifically
**Wants:** Access for past attendance 

---

## 3. Workflow Map (today)

*Show how the work happens now, step by step. Mark 🔴 slow · 🔁 repetitive · ❌ error-prone · 🕳️ falls through the cracks. Use a Mermaid diagram or a photo.*

```mermaid
flowchart TD
  A["Parents come in"] --> B["Sign in on the paper 🔁"] --> C["Workers verify and take the temperature ❌"] --> D[“Sign in sheet is left near the entrance”] 
```

---

## 4. Problem Statement

> **When** parents drop off or pick up their children,
> **Babies Daycare struggles to** efficiently record and organize daily attendance,
> **which costs them** time completing the paperwork and money purchasing paper for the attendance.
> **This happens because** the attendance sheet is manually documented.
> **Right now they** keep a sign in sheet near the entrance, **but** this makes attendance difficult because humans are prone to error and misplacing items.

**They'll know this is solved when:** attendance records are quickly recorded and accuracy is improved as well as retrieval.

*Check: written about your partner, not you. Facts come from your discovery notes. No solution words (app, website, platform, dashboard, AI, automate…).*

---

## 5. Existing vs Desired Solutions

| Area | Today (existing) | Desired | Gap |

| Attendance | Paper sign-in | Digitized attendance records | Handwritten documentation|
| Storage | Physical paper | Digitally saved records | Paperwork in different places |
| Temperature documentation | Handwritten temperature | Digital temperature inputs | Potentially missing temperature |


**Solution type:** [use an existing tool better / automation / custom app / a mix]. *Why does this fit your partner?*
Web application because it provides a way to manage attendance across different devices
---

## 6. Features & Benefits

| Feature (what it does) | Benefit for the partner | MVP or Later? |
|---|---|---|
|Sign-in/out | Record accurate time arrival/departure | MVP |
|Record temperature | Record accurate temperature | MVP |
|Attendance history | past records kept of attendance sheet | MVP |
|Authorized pick-up person list | Safety to know who the child can leave with | Later |
|Downloadable attendance reports | Easy access for departments viewing | Later |

**MVP (2–3 features):**
Sign in and out times
Attendance information with temperature
Viewing history of attendance

**Later:**
Authorized pick-up person on list
Attendance reports that can be downloaded

**Not doing:**
Individual attendance for each child analytics

---

## 7. Tech Stack & Architecture

### Surface
- **Surface:** Web Application 
- **Why:** *Where and how will your partner (or their customers) use it?*
Parents and employees can access the system through multiple devices, because its unsure which type of device will be used, a web application seems more accessible. Right now they plan to buy a tablet for the attendance.

### Stack
| Piece | Choice | Why |
|---|---|---|
| Front end / interface | HTML, CSS, JS | To create the UI |
| Back end / automation logic | Python(Flask) | Processes sign in/out and looks up past records |
| Data | SQLite | reads and writes a database saving the information |
| Outside services / APIs | None | N/A |
| Hosting / where it runs | Local | Demo |

### Architecture
*Show how a trigger or request flows through the system.*

```mermaid
flowchart LR
  T["Parents and Staff input"] --> L["Logic: Python with Flask processes the entry"] --> D[("Data: SQLite stores the attendance record")]
  L --> A["Action: Confirmation shown"]
```

---

## 8. Solution Brief (for your partner)

*One page, written in **plain language**: no tech jargon. You should be able to hand this to your partner.*

**The problem we heard:** [1–2 sentences, in their words] The daycare uses a sheet of paper for attendance and you want a more organized and efficient way to record and view past records.

**What we're building:** [1–2 sentences]  ChildAtCare gives the daycare an application to be able to have a way for parents and staff to record attendance.

**How it will help:** [time saved, money saved, fewer mistakes] It reduces the need to buy paper, saves time finding documents, and keeps everything saved in one location.

**What you'll need to do:** [e.g. "fill out a form when a customer books" / "nothing, it runs automatically"] Keep the tablet near the entrance for parents and staff to use. Staff will continue taking children’s temperatures and enter the readings during check-in. 

**What it won't do (yet):** [scope limits] The daycare will continue using its current pickup verification process. An authorized pickup list and downloadable reports are planned for later.

---

## 9. Demo

*Screenshots, a GIF, a video (under 2 min), or a live link. For automations, show the whole flow from trigger to result.*

<img width="1470" height="956" alt="Screenshot 2026-12-16 at 8 16 20 PM" src="https://github.com/user-attachments/assets/84989fd7-b8d0-4ec8-96c7-86db85dd5a7f" />
<img width="1470" height="956" alt="Screenshot 2026-12-16 at 8 16 24 PM" src="https://github.com/user-attachments/assets/93fd6c59-9aa1-4859-92d5-edac7e129f01" />



---

## 10. Partner Feedback

**Date and format:** December 16, 2026 - video call

- "Seems straight forward"
- "I'd like to known which parent or guardian is picking up each child on there for the sign out"

**What worked:** The local demo showed that a child could be signed in with a temperature, signed out, and found in attendance history by date
**What didn't / was confusing:** Will the attendance sheet prior and the new one be meshed together the next time
**What they'd want next:** Being able to see which child is there and being able to put the parents or guardians name to sign them in and out.

---


## 11. What We Learned

*What you didn't know at first, how you figured it out (which tools, tutorials and AI), where the AI got it wrong, and what you'd do differently.*

Flask can run without SQLite. ChildAtCare uses SQLite because it needs to save attendance history. Flask receives the sign-in and sign-out forms, and SQLite keeps the records after you close the app.
