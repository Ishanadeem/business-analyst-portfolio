# University Fee Payment – Process Flow (Before & After)

> Portfolio case study · fictional university · by Isha Nadeem

## 1. The problem
At a university, students pay their semester fee using a paper **bank challan**.
The process takes **2–3 days**, involves long lines at the bank and the accounts office,
and challans are sometimes lost, so students are marked as "unpaid" by mistake.

The goal is to map how the process works today, find the problems, and design a simpler online process.

## 2. Before: the current process (as-is)

```mermaid
flowchart TD
    A([Student needs to pay fee]) --> B[Go to accounts office<br/>to collect paper challan]
    B --> C[Wait in line at the bank]
    C --> D[Pay at bank counter]
    D --> E[Bank stamps the challan]
    E --> F[Take stamped challan back<br/>to accounts office]
    F --> G[Staff enter payment<br/>into the system by hand]
    G --> H{Entry correct?}
    H -- Yes --> I([Fee marked as paid])
    H -- No --> J[Student shows challan again<br/>to fix the record]
    J --> G
```

**Time taken:** about 2–3 days · **Visits:** 3 (accounts office → bank → accounts office)

## 3. Problems found

| # | Problem | Why it matters |
|---|---|---|
| 1 | Students must visit the accounts office **twice** and the bank once | Wastes time and causes long lines, especially near the deadline |
| 2 | Payments are **typed in by hand** | Typing mistakes mark paid students as "unpaid" |
| 3 | Paper challans can be **lost** | Students have no proof of payment |
| 4 | Students **can't see** whether their fee was recorded | They call or visit the office to check |

## 4. After: the improved process (to-be)

```mermaid
flowchart TD
    A([Student needs to pay fee]) --> B[Log in to student portal]
    B --> C[Download e-challan<br/>with a unique payment ID]
    C --> D{How to pay?}
    D -- Mobile banking / app --> E[Pay using the payment ID]
    D -- Bank branch --> F[Pay at any branch<br/>using the payment ID]
    E --> P{Payment successful?}
    F --> P
    P -- No --> D
    P -- Yes --> G{Bank confirmation received?}
    G -- Yes --> H([Fee marked as paid<br/>+ email receipt to student])
    G -- Not within 1 day --> K[Accounts staff check<br/>the payment ID with the bank]
    K -- Payment found --> H
    K -- Not found --> D
```

**Time taken:** a few minutes · **Visits:** 0 (or 1 if paying at a bank branch)

## 5. How the new process fixes each problem

| Problem | Fix in the new process |
|---|---|
| 1. Too many visits | Challan is downloaded online and can be paid from a phone |
| 2. Typing mistakes | The bank confirms payment to the system automatically, so nobody types it in |
| 3. Lost challans | The e-challan and email receipt are always available in the portal |
| 4. No status visibility | The portal shows "Paid" with the date as soon as the bank confirms |

## 6. How we would measure success

| What to measure | Before | Target after |
|---|---|---|
| Time to complete payment | 2–3 days | Same day |
| Wrong "unpaid" records per semester | Many | Close to zero |
| Students visiting accounts office about fees | Most students | Only special cases |

The "before" values are assumptions for this fictional case. In a real project I would measure them first.

## 7. Skills shown
Process mapping (as-is / to-be) · Problem identification · Process improvement · Success metrics (KPIs)
