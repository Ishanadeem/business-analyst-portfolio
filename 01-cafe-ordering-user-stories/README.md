# Café Ordering App – User Stories

> Portfolio case study · fictional café · by Isha Nadeem

## 1. The problem
**Chai Corner** is a small café near a university in Lahore. At lunchtime, students wait
10–15 minutes in line just to place an order, and staff often get orders wrong when it is busy.

The owner wants a **simple mobile ordering app** so customers can order and pay before they arrive,
and pick up their food without waiting in line.

## 2. Goals
- Cut waiting time at the counter during lunch hours
- Reduce wrong orders
- Let the owner see what sells the most

## 3. Users
| User | What they need |
|---|---|
| **Customer** (mostly students) | Order quickly from their phone and know when food is ready |
| **Café staff** | See new orders clearly and mark them as ready |
| **Owner** | Update the menu and see daily sales |

## 4. User stories

| ID | User story | Priority |
|---|---|---|
| US-01 | As a **customer**, I want to **see the menu with prices** so that I can choose quickly. | Must |
| US-02 | As a **customer**, I want to **add items to a cart** so that I can order more than one thing at once. | Must |
| US-03 | As a **customer**, I want to **pay online or choose cash on pickup** so that I can pay the way I like. | Must |
| US-04 | As a **customer**, I want to **get a notification when my order is ready** so that I don't wait at the counter. | Must |
| US-05 | As **café staff**, I want to **see new orders on a screen in the order they came in** so that I can prepare them in the right order. | Must |
| US-06 | As **café staff**, I want to **mark an order as "Ready"** so that the customer is notified automatically. | Must |
| US-07 | As the **owner**, I want to **mark an item as "Sold out"** so that customers can't order it. | Must |
| US-08 | As the **owner**, I want to **see a daily sales summary** so that I know which items sell the most. | Could |

**Priority key (MoSCoW):** Must = needed for the first version · Could = nice to have

## 5. Acceptance criteria

Each story is "done" only when all of its acceptance criteria pass.

**US-01 – See the menu**
- **Given** I open the app, **when** the menu loads, **then** I see every item with its name, picture and price.
- **Given** an item is sold out, **when** I view the menu, **then** it is shown as "Sold out" and I can't add it.

**US-02 – Add to cart**
- **Given** I am on the menu, **when** I tap "Add", **then** the item appears in my cart and the total updates.
- **Given** an item is in my cart, **when** I change the quantity to 0, **then** it is removed from the cart.

**US-03 – Pay**
- **Given** my cart is not empty, **when** I go to checkout, **then** I can choose "Pay online" or "Cash on pickup".
- **Given** I pay online, **when** the payment succeeds, **then** I see an order number.
- **Given** the payment fails, **when** I return to the app, **then** I see an error and my cart is still saved.

**US-04 – Ready notification**
- **Given** I placed an order, **when** staff mark it as "Ready", **then** I get a notification within 1 minute.

**US-05 – Staff order screen**
- **Given** new orders come in, **when** staff open the order screen, **then** orders are listed oldest first with items and order number.

**US-06 – Mark as ready**
- **Given** an order is on the screen, **when** staff tap "Ready", **then** the order moves to the "Ready" list and the customer is notified.

**US-07 – Sold out**
- **Given** I am the owner, **when** I switch an item to "Sold out", **then** customers see it as unavailable straight away.

**US-08 – Daily sales**
- **Given** I am the owner, **when** I open "Today's sales", **then** I see total orders, total sales in PKR and the top 3 items.

## 6. Out of scope (for version 1)
- Home delivery
- Loyalty points and discounts
- Table booking

## 7. How the order moves

```mermaid
flowchart TD
    A[Customer places order] --> B{How to pay?}
    B -- Pay online --> P[Customer pays in the app]
    B -- Cash on pickup --> C[Order appears on staff screen]
    P --> C
    C --> D[Staff prepare food]
    D --> E[Staff tap 'Ready']
    E --> F[Customer gets notification]
    F --> G[Customer picks up food<br/>and pays now if cash]
```

## 8. Skills shown
User stories · Acceptance criteria (Given / When / Then) · MoSCoW prioritisation · Scope definition · Stakeholder needs
