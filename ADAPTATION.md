# Part C – System Adaptation

## New Requirements

The Njangi group grows from 12 to 60 members.

Additional requirements include:

- Members can pay several rounds in advance.
- Two members can exchange beneficiary turns.
- A member can leave during a cycle.
- The system must calculate a pro-rata refund.
- The beneficiary order must remain correct.

## Limitations of the Original System

The original implementation assumes a fixed membership list and one payment per member per round.

It does not support advance payments, beneficiary swaps, member departures or refunds.

## Proposed Changes

- Increase membership capacity to 60.
- Introduce a more flexible beneficiary structure, such as a doubly linked list.
- Track payments by member and round.
- Support advance payment balances.
- Calculate refunds based on the applicable remaining contribution period.
- Preserve the beneficiary order when members leave or exchange turns.

## Updated Tests

The adapted implementation should test:

1. Membership growth to 60.
2. Advance payments.
3. Beneficiary turn exchanges.
4. Member departure during a cycle.
5. Pro-rata refund calculation.
6. Preservation of beneficiary order.

## Performance Measurements

The adapted implementation must be benchmarked using datasets 1,000 times larger than the original benchmark datasets.

The new measurements should be recorded after implementing the changes.