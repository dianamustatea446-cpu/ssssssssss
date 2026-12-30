# Research intelligence loop

Every experiment updates a state, and the state chooses the next experiment. Without this the
work is a list of tests; with it, it is a search.

## State, per program

```
model          the application's objects, roles, boundaries, and workflows
surface        every reachable operation, with its shape
hypotheses     live, refuted, and stuck, each with its evidence for and against
experiments    what was run, with what result, and what it changed
unknowns       the questions the current evidence cannot answer
next           the ranked queue of experiments
```

## The update rule

After each experiment:

1. **Record the observation** - wire-level, reproducible, in the evidence log.
2. **Update the hypothesis** - did it gain or lose support? Move it between live / refuted /
   stuck. Add the observation to the contradictory-evidence register if it argues against.
3. **Update the surface** - the operation now has a state: clean, candidate, blocked.
4. **Update the model** - if the result taught you something structural (a default, a
   boundary, an identifier form), write it into the model where the next run will read it.
5. **Re-rank the queue** - a negative that eliminates three hypotheses can promote a
   different area; a positive that opens a new object can demote everything else.
6. **Name the next experiment** - if you cannot name it, the loop has stopped and that is the
   moment to change surface, not to repeat a test.

## Using previous results to choose

- A confirmed default value (a permission that applies when a field is omitted) turns every
  creation endpoint into a candidate for the same question.
- A confirmed deny shape (which status, which body, which reason field) becomes the control
  signature for the rest of the program.
- A confirmed structural negative (organisation derived from the credential on every route)
  closes an entire class and must be recorded as such, so it is never re-explored.
- A stuck hypothesis with no cheap experiment left is parked, not deleted, because a new
  capability or a new interface can revive it.

## What the loop is for

Not to be thorough. To make each run answer a question that the previous run made askable.
