# Zippto Night Owl Analytics
## 12-Question Business Analysis Report

**Project:** Late-night delivery launch analysis  
**Analysis period:** 3 August 2026 – 22 November 2026 (16 weeks)  
**Launch date:** 28 September 2026  
**Night window:** 12:00 AM–3:59 AM IST (hours 0–3)  
**Prepared for:** Business and leadership stakeholders

---

# 1. Executive Summary

This report evaluates Zippto's midnight-to-4 AM delivery launch across four cities. It examines demand, city performance, average order value, delivery operations, contribution margin, customer repeat behaviour, refunds, data quality and the free-delivery experiment.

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

Zippto has meaningful late-night demand and encouraging repeat behaviour. However, the current night operating model is not profitable under the supplied cost assumptions.

The free-delivery experiment increased order frequency, but the additional activity came with substantially worse economics.

The recommended approach is to improve night profitability and test targeted promotions instead of introducing unrestricted free delivery.

---

# 2. Scope and Methodology

### Definitions

- **Night order:** Order placed between 00:00:00 and 03:59:59 IST.
- **Day order:** Order placed outside the defined night window.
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

There were **102,224 raw rows with UTC-stamped timestamps**.

Refund rows were identified using the `-R` suffix and matched to their original order IDs. For profitability and refund comparisons, refunds were attributed to the original order's time period.

### Important interpretation note

The before-and-after launch order-volume comparison is descriptive. It should not automatically be interpreted as proof that the launch caused the increase.

---

# 3. Complete Answer and Query Summary

| No. | Business question | Answer | Query / calculation |
|---|---|---|---|
| 1 | Delivered orders after cleaning across 16 weeks | **316,981** | Count delivered records after deduplication and test-order exclusion. |
| 2 | Net GMV by city since launch | **Bengaluru ₹3,21,23,771.74; Mumbai ₹2,91,64,027.49; Gurugram ₹1,70,17,372.66; Hyderabad ₹1,68,15,852.52.** | Group since-launch delivered orders by city, add matched negative refund GMV, and rank descending. |
| 3 | Share of since-launch orders that were night orders | **16.89%** | Night delivered orders / total since-launch delivered orders × 100. |
| 4 | Night versus day AOV | **Night ₹475.08; Day ₹575.30** | Average GMV grouped by night/day period. |
| 5 | Night versus day on-time delivery | **Night 80.31%; Day 66.58%** | On-time delivered orders / valid delivered orders × 100, grouped by period. |
| 6 | Contribution margin per order | **Night −₹24.36; Day +₹94.88** | Net revenue minus rider, packaging and allocated night store costs, divided by delivered orders. |
| 7 | City with most negative night contribution margin | **Hyderabad: −₹54.67 per order** | Group night contribution margin by city and sort ascending. |
| 8 | Night repeat rate | **85.72%** | Customers with 2+ night orders / customers with at least 1 night order × 100. |
| 9 | Refund rate: night versus day | **Night 2.72%; Day 1.81%** | Absolute attributed refund GMV / delivered-order GMV × 100. |
| 10 | Duplicate order rows removed | **3,702** | Raw order rows minus unique order IDs. |
| 11 | Raw rows with UTC timestamps | **102,224** | Count raw timestamp values identified as UTC-stamped. |
| 12 | Free-delivery experiment lift | **14.92% increase in night orders per assigned user** | Compare average night orders per assigned user in free-delivery and control groups. |

---

# 4. Detailed Analysis of the 12 Questions

## Question 1: How many delivered orders are there after cleaning across all 16 weeks?

**Answer: 316,981 delivered orders.**

After deduplicating order IDs, standardizing the dataset and excluding test orders, the final analysis contains 316,981 delivered orders across the 16-week period.

**Query:**

`COUNT(order_id) WHERE status = 'DELIVERED'`

Applied to the cleaned dataset after deduplication and test-order exclusion.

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

**Query / calculation:**

1. Filter delivered orders placed on or after 28 September 2026.
2. Group delivered-order GMV by `city_clean`.
3. Match refund IDs after removing the `-R` suffix to original delivered order IDs in the since-launch cohort.
4. Group matched negative refund GMV by the original order's city.
5. Calculate:

`Net GMV = Gross GMV + Negative Refund GMV`

6. Sort cities by net GMV in descending order.

A total of 5,677 refund rows matched delivered orders in the since-launch cohort. Another 4,328 refund rows did not match that cohort and were not deducted from these city totals.

**Interpretation:**

Bengaluru generates the highest net GMV, followed by Mumbai, Gurugram and Hyderabad. Bengaluru and Mumbai are the two largest contributors to since-launch net GMV.

---

## Question 3: What share of since-launch delivered orders were night orders?

**Answer: 16.89%.**

| Period | Delivered orders | Share |
|---|---:|---:|
| Night | 29,343 | 16.89% |
| Day | 144,383 | 83.11% |
| **Total** | **173,726** | **100.00%** |

**Query / calculation:**

`Night Order Share = (Night Delivered Orders / Total Since-launch Delivered Orders) × 100`

`= (29,343 / 173,726) × 100 = 16.89%`

**Interpretation:**

Approximately one in six delivered orders since launch was placed during the defined night window. This indicates meaningful late-night demand, although demand share by itself does not establish profitability.

---

## Question 4: How does average order value compare between night and day since launch?

| Period | Average order value |
|---|---:|
| Night | ₹475.08 |
| Day | ₹575.30 |
| Difference | −₹100.22 |

Night AOV was **₹100.22 lower**, or approximately **17.42% lower**, than day AOV.

**Query / calculation:**

`AOV = Total GMV / Number of Delivered Orders`

Calculate separately for night and day orders.

`Percentage Difference = ((Night AOV − Day AOV) / Day AOV) × 100`

**Interpretation:**

Night customers spend less per order on average. This matters because late-night delivery has higher rider costs and additional store operating costs. Lower AOV makes it harder for night orders to absorb those costs.

---

## Question 5: What is the on-time delivery percentage for night versus day orders?

| Period | On-time delivery |
|---|---:|
| Night | 80.31% |
| Day | 66.58% |
| Difference | +13.73 percentage points |

**Query / calculation:**

`On-time Rate = (Orders Delivered Within Promised Time / Valid Delivered Orders) × 100`

Calculate separately for night and day using records with valid delivery and promised durations.

**Interpretation:**

Night orders had a higher on-time delivery percentage than day orders in this dataset. This is a positive operational signal.

However, on-time performance should be considered alongside cost and customer outcomes. Better on-time performance does not necessarily mean the night operation is financially sustainable.

---

## Question 6: What is contribution margin per order for night versus day?

Contribution margin is estimated as:

`Contribution Margin = Net Revenue − Rider Cost − Packaging Cost − Allocated Night Store Cost`

Net revenue uses the goods gross-margin assumption, discounts, attributed refunds and delivery fees.

The supplied assumptions include:

- Gross margin on goods: 22%.
- Packaging cost: ₹7 per order.
- Night store operating cost: ₹2,300 per store-night.
- Rider cost varies by delivery hour.

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Average net revenue/order | ₹136.69 | ₹110.87 |
| Average rider cost/order | ₹34.81 | ₹58.00 |
| Packaging cost/order | ₹7.00 | ₹7.00 |
| Allocated store cost/order | ₹0.00 | ₹70.23 |
| **Contribution margin/order** | **+₹94.88** | **−₹24.36** |
| **Total contribution margin** | **+₹13,699,481.55** | **−₹714,893.05** |

**Query / calculation:**

`Net Revenue = 0.22 × (GMV − Discount + Refund GMV) + Delivery Fee`

`Contribution Margin = Net Revenue − Rider Cost − Packaging Cost − Allocated Night Store Cost`

`Contribution Margin per Order = Total Contribution Margin / Delivered Orders`

Night store cost is allocated across the applicable store-night operations, including store-nights with no orders.

**Interpretation:**

Day orders generate a positive estimated contribution margin of ₹94.88 per order. Night orders lose approximately ₹24.36 per order under the current cost assumptions.

The main night cost pressures are higher rider cost, additional night store operating costs, and lower average order value.

A sensitivity check shows that reducing night rider cost from ₹58 to ₹34 per order would move the estimated night contribution margin from −₹24.36 to approximately −₹0.36 per order, assuming all other inputs remain unchanged. This is a scenario, not a forecast or guaranteed saving.

---

## Question 7: Which city has the most negative contribution margin per night order?

**Answer: Hyderabad, at −₹54.67 per night order.**

| City | Night orders | Contribution margin per night order |
|---|---:|---:|
| Bengaluru | 10,070 | −₹4.69 |
| Mumbai | 8,973 | −₹12.34 |
| Gurugram | 5,239 | −₹53.49 |
| Hyderabad | 5,061 | **−₹54.67** |

**Query / calculation:**

`City Night CM per Order = City Total Night CM / City Night Orders`

Group night orders by `city_clean` and sort contribution margin per order in ascending order.

**Interpretation:**

Hyderabad has the weakest night contribution margin per order, narrowly below Gurugram. These cities should be investigated for differences in order density, rider availability and cost, delivery distance, store utilization and order economics.

---

## Question 8: What is the night repeat-customer rate?

**Answer: 85.72%.**

| Customer metric | Count |
|---|---:|
| Customers with at least one night order | 8,968 |
| Customers with two or more night orders | 7,687 |
| Night repeat rate | **85.72%** |

**Query / calculation:**

1. Filter delivered orders to the night period since launch.
2. Group by `customer_id`.
3. Count night orders per customer.
4. Calculate:

`Night Repeat Rate = (Customers with 2+ Night Orders / Customers with 1+ Night Order) × 100`

`= (7,687 / 8,968) × 100 = 85.72%`

**Interpretation:**

A high share of customers who tried night delivery placed another night order during the observed period. This suggests that night usage is not limited to one-time trial behaviour.

This is an observed repeat rate, not a measure of long-term retention. A cohort-based retention analysis would be needed to understand how repeat behaviour changes over time.

---

## Question 9: How does the refund rate compare between night and day?

Refund rate is calculated as refund value divided by delivered-order GMV, using the absolute value of refunds.

| Period | Delivered-order GMV | Refund value | Refund rate |
|---|---:|---:|---:|
| Day | ₹83,063,651.18 | ₹1,503,782.75 | 1.81% |
| Night | ₹13,940,154.26 | ₹378,998.28 | 2.72% |

Night refund rate was **0.91 percentage points higher** than day refund rate. Relative to the day rate, the night rate was approximately 50.3% higher.

**Query / calculation:**

`Refund Rate = (Absolute Attributed Refund GMV / Delivered-order GMV) × 100`

Calculate separately for night and day using the original order's time period.

**Interpretation:**

Refunds consume a larger share of night GMV. The business should investigate night-specific causes such as item availability, picking accuracy, substitutions, delivery handling and customer support resolution.

The comparison is descriptive; it does not identify the cause of the higher night refund rate.

---

## Question 10: How many duplicate order rows were removed?

**Answer: 3,702 repeated order-ID rows were removed beyond the first record for each order ID.**

| Data quality metric | Count |
|---|---:|
| Raw order rows | 340,249 |
| Unique order IDs after deduplication | 336,547 |
| Repeated rows beyond the first occurrence | **3,702** |

**Query / calculation:**

`Repeated Order-ID Rows = Raw Order Rows − Unique Order IDs`

`= 340,249 − 336,547 = 3,702`

**Interpretation:**

The repeated IDs were not all exact duplicate rows. Some reflected the same business order represented with differences such as UTC versus IST timestamps or city spelling variations.

Deduplicating on `order_id` prevents one business order from being counted multiple times.

---

## Question 11: How many raw rows had UTC-stamped timestamps?

**Answer: 102,224 raw rows.**

The dataset contained both timestamps that were already represented in IST and legacy timestamps marked with a UTC `Z` suffix.

**Query / calculation:**

Count raw timestamp values identified as UTC-stamped using the timestamp format and timezone indicator.

**Interpretation:**

The UTC-stamped values were parsed as UTC and converted to Asia/Kolkata. App timestamps without an explicit timezone were interpreted as IST according to the dataset's conventions.

Timezone normalization is essential for correct hour-of-day analysis. Without it, an order could be assigned to the wrong day/night period, affecting demand, AOV, delivery performance, refunds and profitability comparisons.

---

## Question 12: What was the effect of free delivery on night orders per assigned user?

**Answer: The free-delivery group recorded 14.92% more night orders per assigned user than the control group.**

| Metric | Control | Free delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Users with at least one night order | 4,426 | 4,542 |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.650 | 0.747 |
| Night-order conversion | 21.18% | 21.53% |
| Average order value | ₹474.54 | ₹475.54 |
| Contribution margin per order | −₹11.17 | −₹35.74 |
| Contribution margin per assigned customer | −₹7.26 | −₹26.69 |

### Order-frequency result

- Difference in night orders per assigned user: **0.0966**
- 95% confidence interval: **0.067 to 0.1262**
- Welch t-test p-value: **1.66 × 10⁻¹⁰**
- Relative lift: **14.92%**

The order-frequency difference is statistically significant under the test used.

### Conversion result

- Control conversion: **21.18%**
- Free-delivery conversion: **21.53%**
- Difference: **0.35 percentage points**
- Conversion z-test p-value: **0.3773**

The conversion difference is not statistically significant at conventional significance levels.

### Customer economics

Average order value was almost the same in both groups: ₹474.54 for control and ₹475.54 for free delivery.

However, contribution margin per assigned customer was substantially worse in the free-delivery group:

- Control: **−₹7.26**
- Free delivery: **−₹26.69**
- Difference: **−₹19.43 per assigned customer**

The estimated difference had a 95% confidence interval of approximately **−₹20.81 to −₹18.05**, with a very small p-value (approximately **5.10 × 10⁻¹⁶⁶**).

**Query / calculation:**

`Night Orders per Assigned User = Total Night Orders / Assigned Users`

`Percentage Lift = ((Free Delivery Rate − Control Rate) / Control Rate) × 100`

Compare the assigned-user averages using a Welch t-test. Compare conversion rates using a two-proportion z-test.

**Interpretation and recommendation:**

Free delivery increased order frequency, but did not produce a statistically significant increase in the share of assigned customers who placed at least one night order. AOV was also nearly unchanged.

Most importantly, contribution margin per assigned customer was substantially worse in the free-delivery group.

**Recommendation:** Do not roll out free delivery universally based only on the order-frequency lift. First test targeted incentives, minimum basket values, customer or city segments, and operational cost improvements. Evaluate incremental contribution margin alongside order frequency and conversion.

---

# 5. Overall Business Recommendations

1. **Improve night unit economics before scaling.** Night contribution margin is negative under the current assumptions.
2. **Prioritize Hyderabad and Gurugram for diagnosis.** They have the most negative city-level night contribution margins per order.
3. **Investigate the night refund gap.** Night refunds represent a higher share of GMV than day refunds.
4. **Protect the positive customer signal.** The observed night repeat rate is encouraging; understand which customer cohorts and use cases drive it.
5. **Use targeted promotions rather than blanket free delivery.** The experiment increased order frequency but worsened contribution margin per assigned customer.
6. **Improve operational efficiency.** Rider cost, order density, store utilization and delivery distance are important levers to investigate.
7. **Keep monitoring by city and hour.** A single overall night metric can hide meaningful differences between operating areas and hours.

---

# 6. Limitations and Assumptions

- The analysis is based on the supplied business-case dataset and its stated cost assumptions.
- The 16-week before-and-after launch order-volume comparison is descriptive and should not be interpreted as proof that the launch caused the increase.
- The night repeat rate is measured over the observed period; it is not a formal long-term retention metric.
- Contribution margin depends on the provided gross-margin, rider-cost, packaging-cost and store-cost assumptions. Changes to these assumptions will change the result.
- The free-delivery experiment results should be interpreted within the experiment's assignment and analysis design. Statistical significance does not by itself establish long-term business value.
- Refund rows were matched to original orders where possible. Unmatched refund rows were not allocated to the since-launch city totals.

---

# 7. Conclusion

The analysis shows that Zippto has meaningful late-night demand and encouraging repeat behaviour. Night service also has a higher observed on-time delivery rate than day service.

However, night orders have lower AOV, a higher refund rate and negative contribution margin under the current operating-cost assumptions.

The free-delivery experiment increased night order frequency, but did not significantly improve conversion and was associated with materially worse contribution margin per assigned customer.

The recommended path is to improve night unit economics, investigate city-level cost differences and refunds, and use targeted experiments before expanding incentives or scaling the service further.

**Final business recommendation: Prioritize profitable night operations over order growth at any cost.**