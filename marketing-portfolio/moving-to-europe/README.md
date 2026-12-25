# Moving to Europe?

**Would a pension letter find you in Portugal?**

A person packing for an international move can probably remember an old employer. They may have no idea which pension provider still holds their address. This campaign starts with that job and gives the reader a way to check.

[One-page pitch](Moving-to-Europe.pdf) · [Watch the 60-second example](3-Films/01-Old-pension.mp4?raw=true) · [Explore the dashboard](2-Dashboard/Campaign-dashboard.pdf?raw=true) · [Download Power BI and Python](Analytics-kit.zip?raw=true)

[![Portugal carousel cover with an envelope in a blue door](previews/portugal.jpg)](1-Campaign/Portugal-LinkedIn.pdf) | [![Germany carousel cover with an envelope in a red mailbox](previews/germany.jpg)](1-Campaign/Germany-LinkedIn.pdf)
:---:|:---:
[Portugal carousel](1-Campaign/Portugal-LinkedIn.pdf) · [Checklist](1-Campaign/Portugal-checklist.pdf?raw=true) | [Germany carousel](1-Campaign/Germany-LinkedIn.pdf) · [Checklist](1-Campaign/Germany-checklist.pdf?raw=true)

**Independent portfolio concept by Saimun Rahman Sunny.** GPI Europe is the reference brand. This work has no company endorsement or approval. All campaign figures are simulated. The financial material is for editorial review only and requires professional review before use.

## 1. From a LinkedIn post to a useful task

> The boxes are labelled. The keys are ready. But where would a statement from the job you left ten years ago land?

The Portugal post leads to a one-page checklist. A reader who knows only their employer’s name can use the [UK contact finder](https://www.gov.uk/find-pension-contact-details). It returns contact information and cannot confirm a pension or balance. The Germany edition pairs that task with a different question about the German tax ID letter.

The proposed checklist is available without a form. The separate tax guide on [GPI’s Portugal page](https://gpieurope.eu/countries/portugal/) requires a request. Someone who chooses the optional email sequence would receive a copy, a country-specific reminder and an invitation to prepare one question. An anonymous download never initiates email.

[Two headline mock-ups](1-Campaign/Headline-test.pdf) · [Publishing plan](1-Campaign/Publishing-desk.pdf) · [Six emails and social copy](1-Campaign/Emails-and-posts.md) · [Accessible text versions](1-Campaign/Editable-copy.md)

## 2. Would you roll out the winning headline?

[![Simulated checklist results by month with a warning about unequal allocation](previews/dashboard.jpg)](2-Dashboard/Campaign-dashboard.pdf?raw=true)

| Six-month simulation | Eligible sessions | Sessions with a download | Rate |
| --- | ---: | ---: | ---: |
| A · Question | 2,977 | 413 | 13.9% |
| B · Descriptive headline | 3,195 | 396 | 12.4% |

**I would hold the rollout.** Version A leads by roughly 1.5 percentage points, but the planned split was equal. The allocation diagnostic is 2.77, above the example threshold of 2.576. I would inspect repeat visits, exclusions and assignment records before estimating lift. The diagnostic alone cannot establish which headline works better.

In the same simulated period, 89 of 172 qualified enquiries led to an attended consultation within 30 days. That is 51.7%. These aggregates cannot tie a meeting to a particular headline.

Download the [clickable PDF](2-Dashboard/Campaign-dashboard.pdf?raw=true) and select **Portugal → Checklist test**, then **Germany** to compare the allocation warning. For the editable version, extract the [analytics kit](Analytics-kit.zip?raw=true) and open `2-Dashboard/PowerBI/Move.pbip` in Power BI Desktop on Windows. The project files and calculations were checked locally. Desktop rendering is unverified.

[Measurement definitions](2-Dashboard/Using-the-dashboard.md) · [Power BI source](2-Dashboard/PowerBI/) · [DAX and project generator](2-Dashboard/build.py)

## 3. Finance in 60 Seconds

| Draft film | Question | Text version |
| --- | --- | --- |
| [Old workplace pension · 60s](3-Films/01-Old-pension.mp4?raw=true) | What can I find with an employer’s name? | [Transcript](3-Films/01-Old-pension.srt) |
| [Portugal · 60s](3-Films/02-Portugal-NIF.mp4?raw=true) | What does a NIF tell me? | [Transcript](3-Films/02-Portugal-NIF.srt) |
| [Germany · 15s](3-Films/03-Germany-short.mp4?raw=true) | Does my tax ID change when I move? | [Transcript](3-Films/03-Germany-short.srt) |

The films use on-screen text and instrumental music. [Optional voiceovers and review sources](3-Films/Series.md) are included.

## 4. What shaped the campaign?

I used a benchmark of 50 selected advice, wealth and relocation brands. Guide references appeared on 38 of the 50 sampled pages. That count measures mentions in retrieved page text. It says nothing about conversion. The proposed test asks whether a specific moving-day task gives the reader a reason to use a guide.

[18-page research report](4-Research/Fifty-firms.pdf) · [Page and LinkedIn evidence](4-Research/Sources.json)

## 5. Reproduce the monthly report

Extract the [analytics kit](Analytics-kit.zip?raw=true) and run these commands from the extracted folder with Python 3.9 or newer. No account access or additional packages are required.

```sh
cd 5-Reporting
python -m unittest -v
python report.py --month 2026-10 --start 2027-01-11 --out example-run
```

**Expected October example** · 7,700 sessions, 158 checklist download sessions, 33 qualified enquiries and 20 attended consultations. The program also creates sample campaign links and a tentative review calendar. It sends nothing and schedules no public posts.

[Sample output](5-Reporting/output/2026-10.md) · [Python workflow](5-Reporting/report.py) · [Tests](5-Reporting/test_report.py) · [How to measure time saved](5-Reporting/Workflow.md)

---

AI assistance supported research, drafting, code, imagery and music. No customer data, live campaign results or time savings are claimed.
