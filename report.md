# Support Ticket Dataset Overview

## 1. What's in the data
- **1,000 tickets.** All of them have the status **Closed**.
- **Numeric fields:** Customer Satisfaction Rating (CSAT) and Customer Age.
- **Category fields:** Gender, Product Purchased (42 products), Ticket Type (5), Ticket Subject (16), Priority (4), Channel (4).
- **Averages:** CSAT is **2.98** and customer age is **44.44**.
- The resolution text and time columns are not reliable (some durations are negative), so this report doesn't use them.

## 2. How tickets are spread across groups

| Ticket Type | Count | Avg CSAT |
|---|---|---|
| Refund request | 210 | 3.00 |
| Billing inquiry | 207 | **3.12** |
| Technical issue | 202 | 2.96 |
| Product inquiry | 195 | 3.02 |
| Cancellation request | 186 | **2.81** |

| Priority | Count | Avg CSAT | | Channel | Count | Avg CSAT |
|---|---|---|---|---|---|---|
| Critical | 271 | 2.91 | | Email | 265 | 2.97 |
| Medium | 260 | 2.91 | | Phone | 250 | **2.90** |
| High | 246 | 3.10 | | Chat | 244 | 3.04 |
| Low | 223 | 3.03 | | Social media | 241 | 3.03 |

- **Gender:** Female 371, Other 320, Male 309.
- **Every group is close to the same size.** Types range from 186 to 210 tickets, priorities from 223 to 271, and channels from 241 to 265.
- **Critical is the most common priority** (271 tickets).

## 3. Ticket subjects
- **Most common:** Network problem (87), Product recommendation (77), Software bug (75).
- **Lowest CSAT:** Delivery problem (**2.62**), Data loss (2.79), Hardware issue (2.80), Cancellation request (2.83).
- **Highest CSAT:** Installation support (**3.23**), Refund request (3.22), Battery life (3.18).

## 4. Products (14 to 34 tickets each)

| Lowest CSAT | Avg (n) | Highest CSAT | Avg (n) |
|---|---|---|---|
| Sony Xperia | 2.44 (27) | Sony PlayStation | 3.42 (26) |
| GoPro Action Camera | 2.54 (24) | Google Pixel | 3.41 (22) |
| Fitbit Versa Smartwatch | 2.60 (20) | Philips Hue Lights | 3.37 (27) |
| Bose QuietComfort | 2.61 (28) | Amazon Kindle | 3.35 (23) |

## 5. Data quality warnings
- **The data looks synthetic.** Groups are close to the same size, and the CSAT gaps are small (2.81 to 3.12 by ticket type).
- **Type and subject don't always match.** In a sample of tickets labelled "Cancellation request", the subjects were "Hardware issue" and "Product setup".
- **Product results rest on small samples.** With only 14 to 34 tickets per product, the rankings may be noise.

## Recommendations
1. **Look at delivery problems and cancellations first.** Delivery problems have the lowest CSAT of any subject (2.62), and cancellation requests have the lowest of any ticket type (2.81). Check the delivery and cancellation steps to see where customers are getting frustrated.
2. **Check whether "Critical" is being overused.** It's the largest priority group (271 tickets) and has one of the lowest CSAT scores (2.91). Write clear rules for when a ticket counts as critical so urgent issues stand out and get faster attention.
3. **Review phone support and the weakest products.** Phone has the lowest CSAT of the four channels (2.90). Sony Xperia (2.44) and GoPro Action Camera (2.54) are the lowest-rated products. Review some of these tickets by hand before acting, given the small samples and the type/subject mismatch.