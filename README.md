# Mingming Li Academic Website

Static academic website at https://xlmmk.com/, published with GitHub Pages from `main`.

## Pages

- `index.html` — profile, recent news, twelve selected papers, and education
- `research.html` — three research areas, methods, experience, and academic service
- `publications.html` — complete papers grouped by publication status, with a separate book chapter section
- `project.html` — research funding, doctoral research, and selected fellowships
- `teaching.html` — teaching assistant experience
- `workshops.html` — conference and seminar presentations
- `contact.html` — professional contact details
- `cv.html` — CV landing page
- `Mingming_Li_CV.pdf` and `Li_CV.pdf` — identical current CV downloads

## Shared paper data

Edit `papers.json` for paper titles, authors, journal details, statuses, links, summaries, and presentation order. Each record contains the public citation, metadata, and optional summary HTML. Preserve the stable paper IDs. Only public content belongs in this file or repository.

Run the standard-library Python generator after changing paper data:

```sh
python3 scripts/build_papers.py
python3 scripts/build_papers.py --check
```

The generator replaces the marked paper blocks in `index.html` and `publications.html` and the `data-group` lists in `research.html` and `project.html`. Edit the `related_papers` groups in `papers.json` to change those lists. The links use the full titles from the citations and point to the existing Publications IDs. Research and Projects keep their own descriptions without repeating review statuses.

All four pages work as static HTML. Homepage titles are plain text and published titles on Publications link to their DOI. Both pages use the same detailed status and summary. The small `paper-links.js` script opens the linked paper’s summary when available and forwards old homepage bookmarks for papers no longer featured to Publications.

The generator displays each article DOI as `doi.org/…` using the DOI link in the title. For an assigned DOI that does not resolve yet, use `pending_doi` with the bare identifier to display it as text. Once it resolves, link the title and remove `pending_doi`.

## Presentation as of January 2, 2027

The homepage features eight papers on economic resources, gender, and education, followed by four on gender, work, and labor markets. The education order is AJS, published BJSE, the solo manuscript submitted to The British Journal of Sociology, published Sex Roles, Social Science Research, ESR, the HSSC assets manuscript, and the housing institutions study. The Psychological Science manuscript remains on Research and Publications. The work order is the conditionally accepted Sex Roles manuscript, WES, the labor contracts manuscript submitted to Social Science Research, and the published HSSC gig-economy article. Summaries are collapsed by default.

The Publications page uses four sections. The Publications page and the CV both list the Sex Roles manuscript first under Work and Labor Market Inequality within Published and Accepted Journal Articles. Both retain the explicit “Conditionally accepted” status.

1. Published and Accepted Journal Articles, grouped by Education and Family (6), Work and Labor Market Inequality (7 published and 1 conditionally accepted), and Other Interdisciplinary Research (9).
2. Journal Manuscripts, with two groups called “Revision and Resubmission” and “Submitted or Under Review”.
3. Work in Progress.
4. Book Chapters.

Keep the author-confirmed detailed status labels and journal names. Preserve a clear distinction between the invited chapter in preparation and the volume under contract, with expected publication in June 2027. Do not restore the removed BMC Psychology manuscript without the author's instruction. BMC Psychology may still appear in the reviewer service list.

Keep paper summaries focused on the research question, findings, and contribution. Verify new claims against the source paper. Unpublished papers have no public PDF and retain email request links. Conference entries contain dates, event, location, and presentation title, without added summaries.

Use the month of the talk (MM/YYYY) in conference listings, news, and the CV. Sort talks by the actual presentation date, newest first. Follow the title slide when it differs from the preliminary program or the later journal article. The NEPS, LIfBi, and Trento titles have been checked against the slides.

Use title case for page and section headings, sentence case for controls, and the original capitalization for formal titles. Keep dates in prose and page footers in words. Use the shared stylesheet for line wrapping so long titles adapt to different screen widths.

## Updating and checking

Use the latest Word CV as the source for the complete list of journals reviewed. Keep the names and order on `research.html` consistent with the CV. The Doctoral Scholarship runs from 12/2026 to 03/2027. Research experience uses Centre for Economic and Regional Studies (KRTK), Institute of Economics, and PI Ágnes Szabó-Morvai. Both downloadable PDFs must reflect these details.

Align facts with the latest CV while retaining useful web detail. Distinguish the FWF project period (10/2023–09/2027) from the author's research appointment (10/2023–09/2026). Keep EPoS projects, led by Mingming Li, ahead of the FWF project. Limit homepage news to three current items.

Update both PDF files to the same exported CV and refresh the CV query version and actual update date. Keep the Word source, unpublished manuscripts, private proposals, backups, and render images outside this public repository.

Preview locally with `python3 -m http.server 8765`. Check the generated pages, navigation and fragment links, summaries, responsive layout, and PDF downloads before publishing. Preserve the existing GitHub Pages hosting and custom domain.
