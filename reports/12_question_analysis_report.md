# Zippto Night Owl Analytics
## 12-Question Business Analysis Report

**Project:** Late-night delivery launch analysis  
**Analysis period:** 3 August 2026 – 22 November 2026 (16 weeks)  
**Launch date:** 28 September 2026  
**Night window:** 12:00 AM–3:59 AM IST (hours 0–3)  
**Prepared for:** Business and leadership stakeholders

---

# 1. Executive Summary

This analysis evaluates Zippto's midnight-to-4 AM delivery launch across four cities. It examines demand, city performance, average order value, delivery operations, contribution margin, customer repeat behaviour, refunds and the free-delivery experiment.

### Key findings

- **316,981 delivered orders** remained after cleaning, deduplication and exclusion of test orders.
- Since launch, **173,726 delivered orders** were recorded, of which **29,343 (16.89%)** were night orders.
- Night AOV was **₹475.08**, compared with **₹575.30** during the day.
- Night on-time delivery was **80.31%**, compared with **66.58%** during the day.
- Night contribution margin was **−₹24.36 per order**, while day contribution margin was **+₹94.88 per order**.
- Hyderabad had the most negative city-level night contribution margin at **−₹54.67 per order**.
- **85.72%** of customers who placed at least one night order placed two or more night orders.
- Free delivery increased night orders per assigned user by **14.92%**, but did not significantly improve conversion and substantially worsened contribution margin per assigned customer.

### Overall conclusion

Zippto has meaningful late-night demand and encouraging repeat behaviour. However, the current night operating model is not profitable under the supplied cost assumptions. Free delivery increases order frequency, but the additional activity does not currently translate into attractive unit economics.

The recommended approach is to improve night profitability and test targeted promotions instead of introducing unrestricted free delivery.

---

# 2. Scope and Methodology

### Definitions

- **Night order:** Order placed between 00:00:00 and 03:59:59 IST.
- **Day order:** Order placed outside the night window.
- **Since launch:** Orders placed on or after 28 September 2026, 00:00 IST.
- **Delivered-order analysis:** Delivered orders only, after removing duplicate order IDs and test orders.
- **Net GMV:** Delivered-order GMV plus the negative value of refunds attributed to the corresponding original orders.

### Data cleaning

The raw dataset contained 340,249 order rows and 336,547 unique order IDs.

The cleaning process included:

1. Removing repeated order IDs and retaining one record per order ID.
2. Excluding test orders from business analysis.
3. Standardizing city names into Bengaluru, Mumbai, Gurugram and Hyderabad.
4. Converting mixed UTC and IST timestamps into a consistent IST timeline.
5. Preserving missing promotional codes where no promotion was used.
6. Not treating missing delivery durations on cancelled or refunded records as zero.

After cleaning and excluding test orders, the analysis contained 335,647 business records, including 316,981 delivered orders.

There were 102,224 raw rows with UTC-stamped timestamps.

Refund rows were identified using the `-R` suffix and matched to their original order IDs. For profitability and refund comparisons, refunds were attributed to the original order's time period.

### Important interpretation note

The before-and-after launch order-volume comparison is descriptive. It should not automatically be interpreted as proof that the launch caused the increase.

---

# 3. Answers to the 12 Business Questions

## Complete Answer and Query Table

| No. | Business question | Answer | Analysis query / calculation |
|---|---|---|---|
| 1 | Delivered orders after cleaning across 16 weeks | **316,981** | Count records where status = DELIVERED after deduplication and test-order exclusion. |
| 2 | Net GMV by city since launch | **Bengaluru ₹3,21,23,771.74; Mumbai ₹2,91,64,027.49; Gurugram ₹1,70,17,372.66; Hyderabad ₹1,68,15,852.52.** | Group since-launch delivered orders by city; add matched negative refund GMV; sort descending. |
| 3 | Share of since-launch orders that were night orders | **16.89%** | Night delivered orders / total since-launch delivered orders × 100. |
| 4 | Night versus day AOV | **Night ₹475.08; Day ₹575.30** | Average GMV grouped by night/day period. |
| 5 | Night versus day on-time delivery | **Night 80.31%; Day 66.58%** | Average on-time indicator grouped by night/day × 100. |
| 6 | Contribution margin per order | **Night −₹24.36; Day +₹94.88** | Net revenue minus rider cost, packaging cost and allocated night store cost; divide total contribution margin by delivered orders. |
| 7 | City with most negative night contribution margin | **Hyderabad: −₹54.67 per order** | Group night contribution margin by city and sort ascending. |
| 8 | Night repeat rate | **85.72%** | Customers with 2+ night orders / customers with at least 1 night order × 100. |
| 9 | Refund rate: night versus day | **Night 2.72%; Day 1.81%** | Absolute attributed refund GMV / gross GMV × 100. |
| 10 | Duplicate order rows removed | **3,702** | Raw order rows minus unique order IDs. |
| 11 | Raw rows with UTC timestamps | **102,224** | Count raw timestamp values identified as UTC-stamped. |
| 12 | Free-delivery experiment lift | **14.92% increase in night orders per assigned user** | Compare average night orders per assigned user in free-delivery and control groups; calculate percentage lift. |

---

## Question 1: How many delivered orders are there after cleaning across all 16 weeks?

**Answer: 316,981 delivered orders.**

After deduplicating order IDs, standardizing the dataset and excluding test orders, the final analysis contains 316,981 delivered orders across the 16-week period.

**Query:**

`COUNT(order_id) WHERE status = 'DELIVERED'` on the cleaned dataset after excluding test orders.

**Interpretation:**

This is the cleaned delivered-order baseline used for the business analysis. It avoids inflating order volume through repeated order IDs and test activity.

---

## Question 2: What is net GMV by city since launch, and how do the cities rank?

**Answer:**

| Rank | City | Gross GMV | Refunds | Net GMV |
|---:|---|---:|---:|---:|
| 1 | Bengaluru | ₹3,27,68,928.70 | −₹6,45,156.96 | **₹3,21,23,771.74** |
| 2 | Mumbai | ₹2,97,50,190.00 | −₹5,86,162.51 | **₹2,91,64,027.49** |
| 3 | Gurugram | ₹1,73,51,666.92 | −₹3,34,294.26 | **₹1,70,17,372.66** |
| 4 | Hyderabad | ₹1,71,33,019.82 | −₹3,17,167.30 | **₹1,68,15,852.52** |

**Query:**

1. Filter delivered orders placed on or after 28 September 2026.
2. Group delivered GMV by `city_clean`.
3. Match refund IDs after removing the `-R` suffix to original delivered order IDs in the since-launch cohort.
4. Group matched negative refund GMV by the original order's city.
5. Calculate:

`Net GMV = Gross GMV + Negative Refund GMV`

6. Sort cities by net GMV in descending order.

**Interpretation:**

Bengaluru generates the highest net GMV, followed by Mumbai, Gurugram and Hyderabad. Bengaluru and Mumbai are the two largest contributors to since-launch net GMV.

A total of 5,677 refund rows matched delivered orders in the since-launch cohort. Another 4,328 refund rows did not match that cohort and were not deducted from these city totals.

---

## Question 3: What share of since-launch delivered orders were night orders?

**Answer: 16.89%.**

| Period | Delivered orders | Share |
|---|---:|---:|
| Night | 29,343 | 16.89% |
| Day | 144,383 | 83.11% |
| **Total** | **173,726** | **100.00%** |

**Query:**

`Night order share = (Night delivered orders / Total since-launch delivered orders) × 100`

`= (29,343 / 173,726) × 100 = 16.89%`

**Interpretation:**

Approximately one in six delivered orders since launch was placed during the night window. This indicates meaningful late-night demand, although demand share alone does not establish profitability.

---

## Question 4: How does average order value compare between night and day since launch?

**Answer:**

| Period | Average order value |
|---|---:|
| Night | ₹475.08 |
| Day | ₹575.30 |
| Difference | −₹100.22 |

Night AOV is approximately **17.42% lower** than day AOV.

**Query:**

`AOV = Average delivered-order GMV grouped by hour_band`

`Percentage difference = ((Night AOV − Day AOV) / Day AOV) × 100`

**Interpretation:**

Night customers spend less per order on average. This matters because late-night operations have higher rider costs and additional store operating costs. Lower AOV makes it harder for night orders to absorb those expenses.

---

## Question 5: What is the on-time delivery percentage for night versus day orders?

**Answer:**

| Period | On-time delivery |
|---|---:|
| Night | 80.31% |
| Day | 66.58% |
| Difference | +13.73 percentage points |

**Query:**

`On-time delivery percentage = Average(on_time indicator) × 100`

Calculate separately for night and day delivered orders.

**Interpretation:**

Night deliveries have a higher observed on-time percentage than day deliveries. This is a positive operational signal and suggests that late-night delivery performance is not necessarily the main weakness of the service.

---

## Question 6: What is the contribution margin per order for night versus day?

**Answer:**

| Metric | Night | Day |
|---|---:|---:|
| Delivered orders | 29,343 | 144,383 |
| Average net revenue | ₹110.87 | ₹136.69 |
| Rider cost per order | ₹58.00 | ₹34.81 |
| Packaging cost per order | ₹7.00 | ₹7.00 |
| Allocated night store cost per order | ₹70.23 | ₹0.00 |
| **Contribution margin per order** | **−₹24.36** | **+₹94.88** |
| Total contribution margin | −₹7,14,893.05 | +₹1,36,99,481.55 |

**Query:**

The analysis uses the supplied assumptions:

- Gross margin on goods: 22%.
- Packaging cost: ₹7 per order.
- Night store operating cost: ₹2,300 per store-night.
- Rider cost depends on delivery hour.

Net revenue:

`0.22 × (GMV − Discount + Refund GMV) + Delivery Fee`

Contribution margin:

`Net Revenue − Rider Cost − Packaging Cost − Allocated Night Store Cost`

Contribution margin per order:

`Total Contribution Margin / Delivered Orders`

Night store cost is allocated across the applicable store-night operations, including store-nights with no orders.

**Interpretation:**

Night operations lose approximately ₹24.36 per delivered order, while day operations generate approximately ₹94.88 per order. The major pressure comes from higher night rider costs and fixed night store costs.

The current night operating model therefore requires cost improvements before scaling.

---

## Question 7: Which city has the most negative night contribution margin per order?

**Answer: Hyderabad, at −₹54.67 per night order.**

| City | Night orders | Contribution margin per order |
|---|---:|---:|
| Bengaluru | 10,070 | −₹4.69 |
| Mumbai | 8,973 | −₹12.34 |
| Gurugram | 5,239 | −₹53.49 |
| Hyderabad | 5,061 | **−₹54.67** |

**Query:**

`GROUP BY city_clean WHERE hour_band = 'Night'`

Calculate:

`City Night CM per Order = City Total Night CM / City Night Orders`

Sort the result in ascending order.

**Interpretation:**

Hyderabad has the weakest night unit economics, closely followed by Gurugram. Bengaluru performs comparatively better, with a much smaller negative contribution margin.

Zippto should investigate city-level rider availability, delivery distances, order density and store utilization before expanding night operations uniformly.

---

## Question 8: What percentage of customers who placed a night order placed two or more night orders?

**Answer: 85.72%.**

| Customer metric | Count |
|---|---:|
| Customers with at least one night order | 8,968 |
| Customers with two or more night orders | 7,687 |
| Night repeat rate | **85.72%** |

**Query:**

1. Filter delivered orders to the night period since launch.
2. Group by `customer_id`.
3. Count night orders per customer.
4. Divide customers with at least two night orders by customers with at least one night order.

`Night Repeat Rate = (Customers with 2+ night orders / Customers with 1+ night order) × 100`

**Interpretation:**

The repeat rate is encouraging and suggests that many customers have used the night service more than once. However, repeat behaviour alone does not prove long-term retention or profitability.

---

## Question 9: What is the refund rate for night versus day orders?

**Answer:**

| Period | Gross GMV | Refund GMV | Refund rate |
|---|---:|---:|---:|
| Night | ₹1,39,40,154.26 | −₹3,78,998.28 | **2.72%** |
| Day | ₹8,30,63,651.18 | −₹15,03,782.75 | **1.81%** |

Night refund rate is approximately **0.91 percentage points higher** than day refund rate.

**Query:**

`Refund Rate = (Absolute Attributed Refund GMV / Gross GMV) × 100`

Refunds are matched to their original orders and assigned to the original order's night/day period.

**Interpretation:**

Night orders have a higher refund rate than day orders. Zippto should investigate whether late-night refunds are associated with item availability, substitutions, order accuracy or customer expectations.

---

## Question 10: How many duplicate order rows were removed?

**Answer: 3,702 repeated order rows.**

| Metric | Count |
|---|---:|
| Raw order rows | 340,249 |
| Unique order IDs | 336,547 |
| Repeated rows removed | **3,702** |

**Query:**

`Duplicate Rows Removed = Raw Row Count − Unique Order ID Count`

`= 340,249 − 336,547 = 3,702`

**Interpretation:**

Deduplication was performed using order IDs rather than relying only on exact row matching. This prevents the same order from being counted more than once.

---

## Question 11: How many raw rows had UTC timestamps?

**Answer: 102,224 rows.**

**Query:**

Count raw timestamp values identified as UTC-stamped, including legacy POS timestamp values carrying the `Z` suffix.

**Interpretation:**

The source contained timestamps in different formats. UTC timestamps were converted to IST before assigning the night/day category. This was essential to avoid incorrectly classifying orders around midnight.

---

## Question 12: Did free delivery increase night orders per assigned user?

**Answer: Yes. Free delivery increased night orders per assigned user by 14.92%.**

| Metric | Control | Free delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with night orders | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.650 | 0.747 |
| Conversion rate | 21.18% | 21.53% |
| Average order value | ₹474.54 | ₹475.54 |
| Contribution margin per order | −₹11.17 | −₹35.74 |
| Contribution margin per assigned customer | −₹7.26 | −₹26.69 |

**Query:**

1. Group experiment assignments into control and free-delivery groups.
2. Count night orders for each group.
3. Divide night orders by assigned users.
4. Calculate percentage lift:

`Lift = ((Free Delivery Orders per User − Control Orders per User) / Control Orders per User) × 100`

`= ((0.747 − 0.650) / 0.650) × 100 ≈ 14.92%`

**Statistical findings:**

- Night order frequency increased significantly; Welch t-test p-value was approximately 1.66 × 10⁻¹⁰.
- Conversion changed from 21.18% to 21.53%, but the difference was not statistically significant (p = 0.3773).
- AOV was almost unchanged.
- Contribution margin per assigned customer was substantially worse in the free-delivery group.

**Interpretation:**

Free delivery increased night order frequency, but the increase did not translate into a statistically significant conversion improvement. The free-delivery group also had substantially worse contribution margin per assigned customer.

Therefore, higher order frequency alone is not sufficient justification for a universal free-delivery rollout.

---

# 4. Business Recommendations

Based on the analysis, the following actions are recommended:

1. **Improve night unit economics:** Reduce rider cost and improve order density before expanding the night service.
2. **Investigate Hyderabad and Gurugram:** These cities have the most negative night contribution margins per order.
3. **Investigate night refunds:** Night refunds represent a higher share of GMV than day refunds.
4. **Protect repeat behaviour:** Understand which customers and use cases are driving the observed night repeat rate.
5. **Avoid blanket free delivery:** Use targeted promotions and measure incremental contribution margin rather than order volume alone.
6. **Improve store utilization:** Review the fixed cost of night-enabled stores and the number of orders served per store-night.
7. **Monitor performance by city and hour:** Overall night metrics can hide important differences between operating areas and time periods.

---

# 5. Limitations and Assumptions

- The analysis is based on the supplied dataset and its stated cost assumptions.
- The before-and-after launch comparison is descriptive and does not establish causation.
- Night repeat rate is measured over the observed period and is not a formal long-term retention metric.
- Contribution margin depends on the supplied gross-margin, rider-cost, packaging-cost and store-cost assumptions.
- Refunds were attributed to original orders where a match was available.
- The experiment results should be interpreted within the supplied assignment and analysis design.
- Statistical significance does not automatically establish long-term business value.

---

# 6. Final Conclusion

Zippto's midnight-to-4 AM service has demonstrated meaningful customer demand, positive repeat behaviour and better observed on-time delivery performance than the day period.

However, lower night AOV, higher refunds, increased rider expenses and fixed store operating costs result in negative night contribution margin.

The free-delivery experiment increased night order frequency by 14.92%, but did not significantly improve conversion and was associated with substantially worse contribution margin per assigned customer.

**Final recommendation:** Do not expand unrestricted free delivery or scale night operations uniformly across all cities. First improve night unit economics, investigate city-level losses and refunds, and run targeted experiments that optimize incremental contribution margin rather than order volume alone.

The objective should be to make night demand sustainably profitable, not simply to generate more night orders.

---

**End of Report**