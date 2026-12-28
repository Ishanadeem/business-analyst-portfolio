# Crop Profit Calculator – From Farmer Feedback to a Change

> Case study · real project · public data and answers from five people · by Isha Nadeem

**[Open the calculator](https://crop-choice-tts.streamlit.app)** ·
[See the full project](https://github.com/Ishanadeem/crop-choice-toba-tek-singh)

## 1. The problem
Farmers in Toba Tek Singh, Punjab, choose a crop months before they know what price they will get.
Costs, yield, rent and selling time all change the result, so a crop that looks good can still
lose money.

> **Business question:** How can a farmer check whether a crop is likely to pay, and how much could go wrong?

## 2. Who is affected
| Group | What they need | Where this comes from |
|---|---|---|
| **Tenant farmers** | Include the rent they really pay | Answers from two tenants |
| **Owner farmers** | See the result without rent | My assumption |
| **Sugarcane growers** | Plan for late mill payments | Three growers waited about 2–4 months |
| **Commission agents** | Not studied enough yet | I asked only one agent |

## 3. What I did
1. Collected public data on crops, prices and costs
2. Built a first version of the calculator from that data
3. Asked five people about their own costs, prices and rent
4. Compared their answers with the numbers in the calculator
5. Changed the calculator where the difference mattered most

The five people were two owner farmers, two tenant farmers and one commission agent. All agreed to be
included, and only a summary is shared.

## 4. What the answers showed
| | Farmers (median) | Used in the project | What it means |
|---|---|---|---|
| Wheat cost without rent, Rs per acre | 65,000 | 65,859 | Very close |
| Wheat yield, maunds per acre | 36 | 38 | Close |
| 2024 wheat price, Rs per maund | 2,825 | 3,640 (April market price) | Farmers received less |
| Rent, Rs per acre per year | 105,000 (two tenants) | 70,000 | **Too low for these tenants** |

One maund is 40 kg. The first three rows cover four farmers.

**Main gap:** the first version did not ask for yearly rent, which is how the tenants described it.
Its starting value was also well below what they paid.

**Why not change the price too?** Farmers could already type in their own price, so the tool did not
need a new box for it.

## 5. Requirements
I wrote this list after building the first version, to show what the tool does and what is missing.

| ID | Requirement | Priority | Status |
|---|---|---|---|
| R1 | Enter my own price, yield and costs | Must | Done |
| R2 | See profit per acre and the break-even price | Must | Done |
| R3 | Choose rented or own land | Must | Done |
| R4 | **Enter my own yearly rent** | Must | **Added after feedback** |
| R5 | See what happens if price or yield falls by 20% | Should | Done |
| R6 | Read the main labels in Urdu | Should | Done |
| R7 | Compare wheat with sugarcane | Should | Done |
| R8 | Include the cost of late mill payments | Should | Not done |

## 6. The change: a yearly rent box

**User story:** As a **tenant farmer**, I want to **enter the rent I pay for a year** so that the
profit matches my own situation.

**Acceptance criteria**
- **Given** I rent land, **when** I enter 105,000 as yearly rent for wheat, **then** half of it
  (52,500) is counted, because a summer crop can pay the other half.
- **Given** I grow only wheat that year, **when** I set the share to 100%, **then** the full rent is counted.
- **Given** I own my land, **when** I choose "Own land", **then** no rent is counted.

Automatic tests check all three.

**Effect on wheat, with the other starting values unchanged**

| | Rent 70,000 a year | Rent 105,000 a year |
|---|---|---|
| Profit per acre | Rs 35,461 | Rs 17,961 |
| Break-even price per maund | Rs 2,677 | Rs 3,132 |

With the rent these tenants reported, the profit is **about half**. A tenant using the first version
could have thought wheat was much safer than it was.

```mermaid
flowchart TD
    A[Build first version<br/>from public data] --> B[Ask five people<br/>about their numbers]
    B --> C[Compare answers<br/>with the calculator]
    C --> D{Can farmers already<br/>enter their own number?}
    D -- Yes: price, yield, costs --> E[No new box needed]
    D -- No: yearly rent --> F[Add a yearly rent box]
    F --> G[Test the change]
    G --> H[Next: ask farmers<br/>to try the tool]
    E --> H
```

## 7. Limits
- Five people are too few to represent the district.
- They answered questions about their own numbers. **Nobody has reviewed the calculator yet.**
- Starting costs are 2023-24 averages for Punjab, not for this district.
- The tool does not predict prices, and it is not financial advice.

## 8. What I would measure next
| Question | How I would check | Target |
|---|---|---|
| Can farmers use it alone? | Ask them to find their profit per acre | 4 out of 5 without help |
| Are the results realistic? | Rating from 1 to 5 | Average of 4 or more |
| Does it help them decide? | Ask what they would do differently | At least one clear example each |

These targets are my own starting points. No results exist yet.

## 9. Skills shown
Stakeholder needs · Requirements · User story and acceptance criteria · Gap analysis · SQL and Python ·
Testing · Clear limits
