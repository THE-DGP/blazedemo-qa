# BlazeDemo booking journey: test suite

A small, risk-based test suite for [BlazeDemo](https://blazedemo.com), a public
practice site that simulates booking a flight. I built it to show how I would
approach quality on a travel journey: test the path that earns money first,
write down what *should* happen, and let CI run it every morning.

**Author:** Dev Patel · dvvptl@gmail.com · [std-dev.netlify.app](https://std-dev.netlify.app)

## What's covered

| Layer | Tool | What it checks |
|---|---|---|
| UI, happy path | Playwright + pytest | Home page loads; search works for three routes; a full purchase reaches the confirmation page |
| UI, defects | Playwright + pytest (`xfail`) | Route and price carry through to payment; empty and invalid payment details are rejected |
| Load | Locust | Browse, search and book under light concurrent load; flags any confirmation that fails |
| CI | GitHub Actions | Runs on every push and on weekday mornings; saves an HTML report and load-test CSVs |

## How I chose what to test

1. **Follow the money.** A passenger who can't search, choose and pay is a lost
   booking, so the end-to-end purchase is the first test.
2. **Test the hand-offs.** Defects hide where data moves between pages (route, price).
3. **Distrust the form.** Payment is where bad input causes the most damage.
4. **Write the expectation, not just the observation.** Defect tests describe correct
   behaviour and are marked `xfail`. If a fix lands, pytest reports `XPASS`
   and the mark comes off, so the suite becomes a regression check.

## Run it

```bash
pip install -r requirements.txt
python -m playwright install chromium
pytest --html=report/ui-report.html --self-contained-html
locust -f load/locustfile.py --headless -u 10 -r 2 -t 1m --host https://blazedemo.com --csv report/load
```

Keep load runs small: it's a shared public site.

## What I'd add next

- **Mobile:** Appium for the same journey in a native app.
- **Cross-browser:** run the Playwright suite on BrowserStack (Safari and mobile browsers).
- **Security:** Snyk dependency scan as a CI step; basic checks on the payment form.
- **Accessibility:** axe-core scan on each page of the journey.
- **Performance budgets:** fail CI if 95th-percentile search time passes an agreed limit.

Findings are in [`TEST_REPORT.md`](TEST_REPORT.md).
