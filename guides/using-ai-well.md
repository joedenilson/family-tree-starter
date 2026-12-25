# Using AI well

What other people researching with AI have learned, set beside what we learned ourselves. Checked December 2026.

## Check the links, not just the people

An ancestor can have perfect records and still not be yours, because the link below them was a guess. So:

1. Run `python3 tree.py weakest my-tree/tree.ged I1` (with your own ID). It lists the parent links on your direct line:
   those with a doubt in their notes first, then those with no source, and within each group the ones with most ancestors behind them.
2. Take the top one. Find a record that connects *this* child to *these* parents. A record proving the parents existed doesn't count.
3. Write down the verdict: proven, still probable (and what would settle it), or wrong. All three are progress.
   Add no new ancestors above a link until it holds.

## Have a fresh reader check your best records

Whoever built the tree sees what the tree says. An AI that has been told the answer does too.

- Give a **new chat** only the picture, under a neutral file name, and a neutral question: "Read the third entry. Who was born, when,
  and who are the parents?" Not "Is this Samuel, son of John?"
- Ask for the exact words first and the meaning second, with every unsure word marked.
- Pick the records by lot, and include the ones you feel sure of. Nobody questions those.
- For difficult handwriting use two different AI tools. If they disagree, enlarge the page and look yourself.

## Test the search before you trust "nothing found"

Search for a record you know is there, and for a nonsense name that can't be. If the first finds nothing, or the second
finds something, the search isn't doing what you think.

## Two people, or one?

Same-named people in one parish get merged, or one person gets split, and the tree looks reasonable either way. List every
record of the name with its place, age, relatives and occupation. Then try to build two separate lives. If the records
won't divide without a contradiction, it's probably one person.

## Habits that save work

- **Go through your own box of papers first.** The answer is often in a certificate you already have.
- **Write each record out once**, word for word, and keep the text beside the image. Then nobody has to read it again.
- **One job at a time.** A few pages and a clear question get a better answer than a hundred pages and "what do you see?"
- **Ask for a list of everybody named** in a will or a long letter, with their relationship, before asking what it means.
- **Check the file after every edit** with `tree.py check`. Damage found weeks later is hard to undo.
- **Keep a list of the AI's mistakes.** They repeat. A common one is assuming the county from the nearest place name.
- **Set a stopping point.** An AI told to go back as far as possible will go back further than the evidence does.
- **Number the questions** you send to relatives, ten or so at a time, so a voice message can be matched to them.

## Pictures and stories

- An AI "photo" of an ancestor is a drawing. Label it across the picture itself, because it will be copied without its caption.
  Colouring or sharpening changes faces too: always keep the original.
- An AI life story should use only facts in your tree. Watch for scenery: churches they never attended, work they might have done.

## Where this came from

- [autoresearch-genealogy](https://github.com/mattprusak/autoresearch-genealogy): a much larger free toolkit. The weakest-link and
  fresh-reader checks are its ideas, put in our own words.
- [AI and Genealogy: Brick Walls, Breakthroughs and Blunders](https://dna-explained.com/2026/07/17/ai-and-genealogy-brick-walls-breakthroughs-and-blunders/),
  Roberta Estes, on two tools for handwriting, invented scenery and labelling pictures.
- [AI-assisted genealogy](https://dev.to/nfrankel/ai-assisted-genealogy-9cn), Nicolas Fränkel, on checking the file at every step.
- [Kinbook](https://github.com/flexpa/kinbook), on the nonsense-word test.
- [A genealogy research skill](https://gist.github.com/peas/ee5b0bcdb54a809b6ddee83caff51ca6), from six months of family research in Brazil and Italy.
  It covers those countries well. It also describes using a browser login cookie to query FamilySearch: we don't suggest that.
