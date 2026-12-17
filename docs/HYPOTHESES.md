# NJANGI MANAGEMENT SYSTEM
## System Model and Hypotheses

### 1. System Description

This project models a family Njangi savings group consisting of 12 members. The group operates on a weekly contribution system in which each member is expected to contribute 5,000 FCFA.

The total expected contribution per week is:

12 × 5,000 = 60,000 FCFA.

Each week, one member receives the collected money according to a predetermined beneficiary order.

The beneficiary also contributes during their receiving week. The money is distributed only after all 12 members have completed their contributions.

A member who pays late is subject to a penalty of 1,000 FCFA.

The system aims to organize member information, record contributions, identify late payments, manage the beneficiary order and ensure that distributions follow the group's rules.

### 2. Main Entities

| Entity | Description |
|---|---|
| Member | A registered participant in the Njangi. |
| Payment | A contribution made by a member during a particular round. |
| Round | A weekly contribution period. |
| Beneficiary | The member entitled to receive the collected money in a round. |
| Penalty | An additional amount associated with a late payment. |
| Secretary | The person responsible for managing records and distributions. |

Members are identified using anonymous identifiers such as M001, M002 and M003.

### 3. Main Operations

The system supports the following operations:

1. Register a member.
2. Record a member's contribution.
3. Check whether a payment is late.
4. Calculate and record a late-payment penalty.
5. Check whether all members have paid.
6. Identify the next beneficiary.
7. Distribute the collected money.
8. Advance to the next beneficiary.

Operation frequencies will be calculated from the collected and verified payment records. For initial development, a three-round test dataset will contain up to 36 member-payment records.

The actual operation frequencies must be updated after the dataset has been established.

### 4. System Constraints

1. The initial group contains 12 registered members.
2. Each member is expected to contribute 5,000 FCFA weekly.
3. The expected weekly collection is 60,000 FCFA.
4. Each round has exactly one beneficiary.
5. Beneficiaries follow a predetermined order.
6. A beneficiary must also contribute during their receiving week.
7. A distribution cannot take place until all 12 members have paid.
8. A late payment attracts a penalty of 1,000 FCFA.
9. A member cannot make two valid payments for the same round.
10. The system must preserve the beneficiary order.

### 5. Numbered Assumptions and Reasons

**Assumption 1: Fixed initial membership**

The initial group contains exactly 12 members.

Reason: This reflects the information provided about the family Njangi and establishes the initial system capacity.

**Assumption 2: Fixed contribution amount**

Every member is expected to contribute 5,000 FCFA per week.

Reason: A fixed contribution makes it possible to calculate the expected collection and identify incomplete payments.

**Assumption 3: Definition of a late payment**

A payment is considered late when it is received after the group's agreed weekly payment deadline.

Reason: The system needs a consistent rule for identifying late payments. The exact deadline must be confirmed with the group.

**Assumption 4: Fixed late-payment penalty**

A late payment attracts a penalty of 1,000 FCFA.

Reason: This is the penalty amount provided for the family Njangi. Whether it is added to the contribution or deducted from the beneficiary's amount must be verified.

**Assumption 5: Predetermined beneficiary order**

Members receive the Njangi money according to an established sequence.

Reason: This avoids random selection and ensures that every member has an identifiable position.

**Assumption 6: Complete payment before distribution**

The system does not distribute the collected money until all 12 members have paid their contributions.

Reason: This follows the group's stated distribution rule and prevents incomplete distributions.

**Assumption 7: Duplicate payment definition**

A duplicate payment occurs when the same member has two valid payment records for the same round.

Reason: Each member should have only one valid contribution obligation per round. Corrections and reversals must be recorded separately.

**Assumption 8: Empty and full states**

The payment collection starts empty at the beginning of a new round and is considered complete when all 12 members have paid.

Reason: These states allow the system to identify when a round can begin and when distribution is permitted.

**Assumption 9: No ties in beneficiary selection**

There are no ties because the beneficiary order is predetermined.

Reason: Each member has a unique position in the sequence.

**Assumption 10: Initial system capacity**

The initial system is designed for 12 members, with one beneficiary per round.

Reason: This matches the current group size. The capacity will need to change if membership increases.

### 6. Success Indicator

The main success indicator is the percentage of distributions completed correctly according to the Njangi rules.

The target is 100%.

A distribution is considered correct when:

- All 12 members have paid.
- The expected contribution amount has been respected.
- The correct beneficiary receives the money.
- The beneficiary order is preserved.
- Late-payment penalties are recorded correctly.

The system should also prevent duplicate payments and incomplete distributions.

### 7. Initial System Diagram

```text
             12 REGISTERED MEMBERS
                       |
                       v
              WEEKLY CONTRIBUTIONS
                  5,000 FCFA
                       |
                       v
                PAYMENT RECORDS
                       |
                       v
              CHECK PAYMENT STATUS
                       |
                 ALL PAID?
                  /      \
                NO        YES
                |          |
                v          v
          RECORD LATE   CALCULATE
          PAYMENT       TOTAL POT
          AND PENALTY       |
                |           v
                |      IDENTIFY NEXT
                |      BENEFICIARY
                |           |
                |           v
                |      DISTRIBUTE POT
                |           |
                |           v
                |      ADVANCE ORDER
                |           |
                +-----------+
                      |
                      v
                NEXT ROUND
```

### 8. Limitations of the Initial Model

The initial model is based on a group of 12 members and a fixed weekly contribution.

It does not yet include membership changes, multiple advance payments, arrears, beneficiary exchanges or members leaving during a cycle.

These changes will be considered in Part C of the examination.