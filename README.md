# Virtual Coach redesign: production handoff for Rafael

Dec 14, 2026 · @Libardo

## Overview

The Virtual Coach patient list and the Patient Chart have been redesigned. This doc lists everything to build in production on desktop and mobile, plus the questions only you can answer. Tick each item as you finish it.

- **GitHub:** everything is in the [nelva-virtual-coach](https://github.com/llambrano/nelva-virtual-coach) repo: this doc as the README, the canvas source files in `design/`, and a [clickable prototype](https://llambrano.github.io/nelva-virtual-coach/) of desktop and mobile that opens in any browser.
- **Design to match:** [Nelva Patient Table Redesign](https://claude.ai/artifact/LiwgxbW8gctB1XyT9d5btz) design canvas. The Desktop and Mobile boards are interactive: press Play, then click rows, milestones, headers and buttons. The two "Patient Chart" boards on the right show the old layout. Use them for reference only.
- **What changed:** a milestone strip and summary boxes that act as filters, sortable columns, and rows that open the chart in a lightbox. The chart gets a scrolling body with pinned buttons, a new section order, video and report lightboxes, and a redesigned Virtual Coach row.
- **Data in the mockup** is made up: 15 fictional patients, with "today" set to 11/13/2026. Production uses real patient data and today's date.
- **Program rules** behind the numbers: 14-day program; emails on days 0, 3, 7, 10 and 14. Completed patients stay on the list, marked Completed, for the rest of that month, then drop off the following month.

## 1. Patient list (dashboard)

- [ ] **Milestone strip** above the list: Day 0, 3, 7, 10 and 14, with the day range under each label (Day 0 = days 0–2, Day 3 = days 3–6, Day 7 = days 7–9, Day 10 = days 10–13, Day 14 = last day). Each shows its patient count.
- [ ] **Dot shade by count**: the milestone with the most patients is the darkest green and the one with the fewest is the lightest, scaled in between (#CDEEE0 to #0A5248).
- [ ] **Milestones filter the list**: clicking one shows only patients in that range, and clicking it again shows everyone. The other milestones fade using solid lighter colors, not transparency, so the connecting line never shows through a dot.
- [ ] **Summary boxes filter too**: "enrolled" (everyone), "first week (days 0–7)" and "second week (days 8–14)" work the same way.
- [ ] **Filter bar**: when a filter is on, show "Showing \<filter> · N patients" above the list, with a Clear filter button.
- [ ] **One source for every count**: milestones, summary boxes and list length all come from the same patient list, so the numbers always agree.
- [ ] **Sortable columns**: Patient, Started, Program progress and Next email. Click once to sort and again to reverse. Show an up or down arrow on the active column and a faint up-down arrow on the others.
- [ ] **Whole row opens the chart**: a click anywhere on the row, not just the name or arrow. On hover the row shades, the name underlines and the arrow darkens.
- [ ] **Selected row stays highlighted** after the chart closes: #E6F6F0 background plus a 4px aqua (#2AB7B3) bar on the left.
- [ ] **Stage tags**: Week 1 (days 0–7, mint), Week 2 (days 8–11, blue), Final days (days 12–14, amber), Completed (gray).
- [ ] **Progress bar**: one block per day, with a gap between week 1 and week 2. Dark = done, aqua = today, light = to come. The gap block never takes a color.
- [ ] **Relative dates in the list**: "Today", "Yesterday", "N days ago". Next email: "Today", "Tomorrow", "In N days".

## 2. Patient Chart lightbox

- [ ] **Open the chart in a lightbox** over the list, not on a separate page. Filter, sort, scroll position and the selected row stay exactly as they were.
- [ ] **Pin it to the top of the window**: position: fixed; top: 24px. It opens in the same place whichever row was clicked. Don't center it on the row. (The canvas mockup fakes this because it's one tall board.)
- [ ] **Close it** with a large dark X at the top right or by clicking the dimmed backdrop. No "Back" link. The History button stays in the header.
- [ ] **Pin RESET PROGRESS and REPORT** at the top, under the title. Only the record below them scrolls (max height about 470px on desktop).
- [ ] **Wide scroll bar** for older users: 16px wide, light green handle #9FDCC3 (hover #6FC6A5, dragging #3FB090), at least 56px tall, on a #E9EFED track.
- [ ] **Lock page scroll** while any lightbox is open. The mouse wheel scrolls only inside the lightbox, and the page unlocks on close. Add overscroll-behavior: contain to the scrolling area so the wheel never spills onto the list.
- [ ] **Section order**: contact details → Consent videos → Virtual coach → PostOp Videos. Virtual Coach moves above PostOp because it happens first.
- [ ] **Virtual Coach status row**: replace "Activated" and the solid red DEACTIVATE button with:
  - a mint "● Active" pill (#DDF4EC background, #127672 text, aqua dot);
  - helper text: "Emails go out on days 0, 3, 7, 10 and 14";
  - an outlined "Deactivate" button with a pause icon, sentence case, 44px tall, white background, #B3261E text, 1.5px #E7C3BF border, #FBEDEB background on hover.
- [ ] **Virtual Coach email log**: one line per email sent so far, e.g. "DAY3 11/13/2026 09:00".
- [ ] **Video status wording**: "Watched on Day N (M/D/YYYY)" with a green check, or "Not watched yet" in gray. Remove the red "Not watched" state.

## 3. Videos and the Report

- [ ] **Video titles are clickable**: Care of the Mouth, Irrigation and any other PostOp or consent video. A click plays the video in a lightbox stacked on top of the chart.
- [ ] **Closing the video** with the X or the backdrop returns to the chart, which is still open where it was.
- [ ] **REPORT generates a PDF of the Patient Chart** and saves it automatically to the storage location the practice chose. File name: VirtualCoach\_Report\_\<FirstLast>\_\<MM-DD-YYYY>.pdf, e.g. VirtualCoach\_Report\_ElenaTorres\_11-13-2026.pdf.
- [ ] **Show the report in a lightbox** on top of the chart. The top bar has the file name, a green check, "Saved to \<practice storage> › Virtual Coach Reports", and Download, Print and X buttons.
- [ ] **PDF content**, in this order:
  1. Header: Nelva logo, practice name, "Virtual Coach Patient Report", generated date.
  2. Patient: name, email, phone, program start, program day (e.g. "Day 14 of 14"), stage, Virtual Coach status, next email.
  3. Consent videos with watch status.
  4. Virtual Coach emails sent, with date and time.
  5. PostOp videos with watch status.
  6. Footer: "Confidential patient information".
- [ ] **Stacking order**: Report and video lightboxes sit above the chart, and all three follow the same top-of-window placement and scroll-lock rules.

## 4. Mobile

- [ ] **Patient cards** instead of table rows. A tap anywhere on a card opens the chart, and the last card opened stays highlighted.
- [ ] **Sort by pill buttons** instead of column headers.
- [ ] **Milestone strip** with the same count-based dot shading as desktop.
- [ ] **Chart as a full-screen panel** starting at the top of the screen, with the same X, pinned Reset Progress / Report buttons and scrolling body. Scroll bar 14px wide.
- [ ] **Same as desktop**: section order (Virtual coach before PostOp), Active pill and outlined Deactivate button (helper text shortened to "Emails on days 0, 3, 7, 10, 14"), video lightbox and page scroll lock.
- [ ] **Not yet designed for mobile**: milestone/week filters and the Report preview. Build them like desktop, or wait for the mobile design (see open questions).

## 5. Design specs

Use these values everywhere in Nelva so screens stay consistent. Many users are older surgeons, so sizes are minimums.

| Item | Spec |
| --- | --- |
| Click / touch targets | At least 44 × 44px (buttons, X, row arrows, sort pills) |
| Text size | Body ≥ 13px desktop, ≥ 14px mobile; labels ≥ 11px; contrast ≥ 4.5:1 |
| Fonts | Manrope for headings, numbers and labels; Source Sans 3 for body |
| Teal | #123F43 — text, primary buttons |
| Aqua | #2AB7B3 — accents, focus rings, today marker |
| Deep aqua | #127672 — links, Active text |
| Mint | #DDF4EC — Active pill, Week 1 tag |
| Cream | #F7F5F0 — page and panel background |
| Line | #DCE6E4 — borders |
| Slate | #51686B — secondary text |
| Red | #B3261E — destructive actions only |
| Cards | White, 1px #DCE6E4 border, 16px radius, soft shadow |
| Focus | 2px aqua outline on every interactive element |
| Backdrop | rgba(12,43,46,.55) behind the chart; .74 behind video and report |

## 6. Questions for Rafael

Please answer these before or while building. Some of them change how a feature works.

- [ ] **Reset Progress:** what does it do today? Does it restart the 14-day program from Day 0, clear the video watch history, resend emails, or something else? Should it ask for confirmation first?
- [ ] **Deactivate:** what happens to a deactivated patient? Do emails stop right away, does the patient leave the list, and can they be reactivated? Should we add a confirmation step, e.g. "Stop Virtual Coach emails for Elena Torres?"
- [ ] **Report storage:** which storage options can a practice choose (Google Drive, OneDrive, their practice-management system, other)? Where is it set, e.g. Practice settings?
- [ ] **Report versions:** does each click on REPORT save a new file, or replace that patient's previous report?
- [ ] **Practice name on the report:** where does it come from? The mockup shows a placeholder.
- [ ] **"Watched" status:** if a provider plays a video from the chart, does that count as the patient watching it? It shouldn't.
- [ ] **Watch data:** do we already record which day and date each patient watched each video? The "Watched on Day N (date)" line needs it.
- [ ] **Completed patients:** can the list keep them through the end of the month and drop them the following month?
- [ ] **Mobile:** build the milestone filters and the Report preview like desktop now, or wait for a mobile design?
