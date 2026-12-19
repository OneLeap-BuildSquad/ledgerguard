# Taking part in LedgerGuard

Everyone builds their own LedgerGuard in their own fork. **You do not send your solution to
this repository.** You share a link to it on Discord.

## Sharing your weekly work

1. Build the week's task in your fork and push it.
2. Score it: `python evals/run_evals.py --predictions my_run.csv`.
3. Check that no API key, `.env` file or `data/out/` folder is in your repository.
4. Post your link and score in that week's Discord thread by Saturday (UTC).
5. When the reference code is out on Sunday, compare it with yours.
6. Reply to your own post by Tuesday with your gaps, your learning and where you are stuck.

Both post formats are in the [README](README.md#what-to-share).

## How to compare

You may be using a different model or SDK, so do not compare line by line. Compare these:

- **Score:** which invoices did one get right and the other get wrong?
- **Design:** what did each side split, store or search differently, and why?
- **Cost:** what does each spend per invoice?
- **Failures:** when it goes wrong, does it stop safely or approve a bad invoice?

Write one real gap, not "great learning". A useful example:

> I missed the volume discounts because my chunks cut the price table in two. The reference
> keeps each table whole.

## Did something better than the reference?

Tell us what you changed, why, and the result in score, cost or speed. Small wins count.
Each week we try to check one or two of these and share them with everyone. We ask before
we use your idea or your name.

## Helping others

- Answer questions in the help forum when you can.
- Be kind about other people's code. Feedback is about the work, not the person.
- Ask before showing someone else's mistake in public.

## Fixing this repository

Pull requests here are only for mistakes in the data notes, docs or scoring script.

- Open an issue first, unless it is a typo.
- Keep it to one fix per pull request.
- Run `ruff check .` and `pytest` if you changed Python code.
- Never add paid API calls or secrets to CI.

Pull requests that add a solution will be closed. Please share it on Discord instead.
