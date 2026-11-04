# Next step after Fake It: triangulate, then generalize

The green bar is not evidence that the code works — it is evidence that the code agrees with *one* example. A constant can always agree with one example. So the next step is not to clean up, and not to write the "real" implementation from imagination: it is to write the **second test that the constant cannot satisfy**, watch it fail for the right reason, and only then replace the constant with the general rule. That is Triangulate, and it is what converts a fake into an implementation.

## Where we are

```ts
// shipping.ts
export function shippingCost(weightKg: number): number {
  return 5; // Fake It — hard-coded to satisfy the only test there is
}
```

```ts
// shipping.test.ts
it('charges 5 € for a 1 kg parcel', () => {
  expect(shippingCost(1)).toBe(5);
});
```

Green. Nothing here distinguishes "the fee is 5 €" from "a 1 kg parcel costs 5 €".

## Step 1 — write the next test, from the test list (not from the code)

Pick the next example from the requirement, not one chosen to fit the constant. Here the pricing rule is "3 € base + 2 € per kg", so 4 kg must cost 11 €:

```ts
it('charges 11 € for a 4 kg parcel', () => {
  expect(shippingCost(4)).toBe(11);
});
```

Run it. It must fail, and the failure must be the one you predicted:

```
● charges 11 € for a 4 kg parcel
  Expected: 11
  Received: 5
```

That red bar is the whole point of the step: it *proves* the constant was a stand-in. A test the constant already passes would prove nothing and is not a triangulation — check that the new example makes the current code fail before you touch production code.

## Step 2 — generalize: the smallest change that makes both examples pass

Now, and only now, the constant gets replaced by computation:

```ts
// shipping.ts
const BASE_FEE = 3;
const PER_KG = 2;

export function shippingCost(weightKg: number): number {
  return BASE_FEE + PER_KG * weightKg;
}
```

Both tests green. The constant is gone, and no test was written against the shape of the implementation — both are stated in the language of the domain (parcels and euros).

## Step 3 — check that the fake is actually dead

The constant must now be *killed by the suite*, not merely absent. Sanity check: put `return 5;` back temporarily and confirm a test goes red. If the suite stays green, you added an example that the fake also satisfies, and you are still not triangulated.

Then continue with the next example from the test list — a boundary is usually the next most valuable one (0 kg, a fractional weight, a free-shipping threshold). Do not go hunting for cases to make the formula look complete; take them from the requirement.

## What not to do

- **Do not "clean up" straight to a guessed rule without a failing test.** If you write `BASE_FEE + PER_KG * weightKg` before the 4 kg test exists, you have no evidence the formula is the requirement rather than a plausible-looking invention, and you have lost the red bar that tells you the constant was wrong.
- **Do not delete the fake and write everything at once.** The green/red/green sequence is what keeps the step small and reversible.
- **Do not add a second test the constant passes** ("charges 5 € for a 1 kg parcel, again") and call it triangulation.

## The one legitimate shortcut

If the general rule is already fully known and obvious — you could have typed it the first time — you may skip the second test and go straight to Obvious Implementation. That is a different strategy, chosen up front. It is not available *after* a Fake It: once the constant is in, you owe the suite an example that distinguishes the constant from the rule. Fake It is a loan taken against the next test; triangulation is the repayment.

And if you cannot state a second example at all, the requirement is under-specified — go ask, rather than inventing the rule that happens to make your constant look general.
