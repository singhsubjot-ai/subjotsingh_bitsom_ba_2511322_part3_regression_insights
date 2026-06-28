# Model Comparison Analysis

## Overview
This document compares all regression models developed to predict monthly sales, evaluating their performance, usefulness, and limitations.

---

## Models Summary

| Model Name | Variables Used | R² | Significant? | Business Usefulness |
|------------|----------------|------|--------------|-------------------|
| Simple: Marketing Spend | marketing_spend → monthly_sales | 0.1672 | Yes (p < 0.0001) | Limited - Low explanatory power |
| Simple: Footfall | footfall → monthly_sales | 0.7363 | Yes (p < 0.0001) | High - Strong single predictor |
| Simple: Inventory | inventory_availability_pct → monthly_sales | 0.0131 | Yes (p = 0.0406) | Very Limited - Weak relationship |
| **Multiple Regression** | **7 variables (4 + 3 dummies)** | **0.8144** | **Yes** | **Highest - Recommended** |

---

## Detailed Model Comparisons

### Model 1: Simple Regression - Marketing Spend

**Variables:**
- **Dependent:** monthly_sales
- **Independent:** marketing_spend

**Performance:**
- R² = 0.1672 (16.72%)
- P-value < 0.0001
- Coefficient = +2.50 (positive relationship)

**Business Usefulness:**
Marketing spend shows a positive relationship with sales ($2.50 return per $1 spent), but explains only 17% of sales variation. This indicates marketing is one factor among many, not the primary driver.

**Strengths:**
- Statistically significant
- Clear positive ROI
- Easy to interpret and communicate

**Limitations:**
- Low explanatory power (83% of variation unexplained)
- Ignores other important factors (foot traffic, location, etc.)
- May overstate marketing effect due to confounding variables
- Not sufficient for reliable sales forecasting

**Recommendation:**  
Use as a supplementary metric for marketing ROI analysis, but not for sales prediction.

---

### Model 2: Simple Regression - Footfall

**Variables:**
- **Dependent:** monthly_sales
- **Independent:** footfall

**Performance:**
- R² = 0.7363 (73.63%)
- P-value < 0.0001
- Coefficient = +56.76 (strong positive relationship)

**Business Usefulness:**
Footfall is the **single best predictor** of monthly sales, explaining 74% of variation. This makes intuitive sense: more customers in the store = more purchases.

**Strengths:**
- Very high R² for a single-variable model
- Highly statistically significant
- Direct, actionable insight (drive more traffic)
- Strong for quick forecasting

**Limitations:**
- Still leaves 26% of variation unexplained
- Doesn't account for regional differences or other operational factors
- Assumes footfall quality (conversion rate) is constant
- May be correlated with unmeasured factors (store size, location quality)

**Recommendation:**  
Excellent as a standalone model for rough forecasting and capacity planning. Best simple model available.

---

### Model 3: Simple Regression - Inventory Availability

**Variables:**
- **Dependent:** monthly_sales
- **Independent:** inventory_availability_pct

**Performance:**
- R² = 0.0131 (1.31%)
- P-value = 0.0406 (marginally significant)
- Coefficient = +2,480.91 (positive relationship)

**Business Usefulness:**
While statistically significant, inventory availability explains only 1.3% of sales variation. This suggests inventory levels in the dataset are generally high enough not to be a major constraint.

**Strengths:**
- Statistically significant (barely)
- Confirms that inventory availability does matter
- Positive direction aligns with business intuition

**Limitations:**
- Extremely low explanatory power
- May reflect that stores already maintain adequate inventory (no variation to detect)
- Not useful for sales forecasting
- Effect size uncertain

**Recommendation:**  
Not recommended as a standalone model for prediction. However, may still be important as a guardrail metric (low inventory can hurt sales even if it doesn't explain average variation).

---

## Multiple Regression Model (RECOMMENDED)

### Variables Used

**Dependent Variable:**
- monthly_sales

**Independent Variables:**
1. marketing_spend (continuous)
2. footfall (continuous)
3. inventory_availability_pct (continuous)
4. customer_rating (continuous)
5. region_North (dummy variable)
6. region_South (dummy variable)
7. region_West (dummy variable)

**Reference Category:** East region

---

### Performance Metrics

| Metric | Value |
|--------|-------|
| R² | 0.8144 (81.44%) |
| Adjusted R² | 0.8102 (81.02%) |
| Observations | 320 |
| Variables | 7 |
| Improvement over best simple model | +7.81 percentage points |

---

### Significant Variables

| Variable | Coefficient | P-Value | Significant? |
|----------|-------------|---------|--------------|
| **Intercept** | 80,627.44 | 0.0993 | No (marginal) |
| **marketing_spend** | +1.20 | < 0.0001 | ✅ Yes |
| **footfall** | +33.98 | < 0.0001 | ✅ Yes |
| **inventory_availability_pct** | +2,887.04 | < 0.0001 | ✅ Yes |
| **customer_rating** | +11,104.99 | 0.0254 | ✅ Yes |
| **region_North** | +8,661.45 | 0.2351 | ❌ No |
| **region_South** | +21,977.86 | 0.0030 | ✅ Yes |
| **region_West** | +17,042.22 | 0.0094 | ✅ Yes |

**5 out of 7 variables are statistically significant** at α = 0.05.

---

### Business Usefulness

**Strengths:**
1. **Highest Explanatory Power:** Explains 81% of sales variation, a substantial improvement over simple models.
2. **Multiple Levers:** Quantifies the impact of several business actions simultaneously (marketing, inventory, customer experience, location strategy).
3. **Controls for Confounding:** Isolates the independent effect of each variable, avoiding misleading simple correlations.
4. **Regional Insights:** Identifies that South and West regions significantly outperform East.
5. **Actionable:** Provides specific coefficients for investment prioritization (e.g., $1.20 return on marketing, $34 per additional visitor).
6. **Robust:** High adjusted R² confirms the model isn't overfitting.

**Practical Applications:**
- **Sales Forecasting:** Predict next month's sales given planned marketing, expected footfall, etc.
- **Investment Prioritization:** Compare ROI of marketing spend vs. improving customer ratings vs. inventory improvements.
- **Regional Strategy:** Allocate resources to high-performing regions (South, West).
- **Performance Benchmarking:** Identify stores with large residuals (underperforming or overperforming relative to model).

---

### What the Model Does NOT Capture (Limitations)

1. **19% of Variation Unexplained**  
   - Store size/square footage
   - Local competition intensity
   - Parking availability
   - Store cleanliness and layout
   - Product assortment differences
   - Staff quality and training levels
   - Local economic conditions

2. **Linearity Assumption**  
   - Assumes each variable has a constant marginal effect across all levels
   - May not hold at extremes (e.g., very high marketing spend may have diminishing returns)
   - Doesn't capture interaction effects (e.g., marketing may be more effective when footfall is already high)

3. **Time Limitations**  
   - Only 4 months of data (Jan-Apr 2025)
   - May not capture seasonal patterns beyond the holiday_flag variable
   - Long-term trends and cyclical effects unknown

4. **Sample Limitations**  
   - 80 stores across 4 regions
   - Results may not generalize to new regions or very different store formats
   - Some store types or regions may be underrepresented

5. **Causation vs. Correlation**  
   - Regression shows **association**, not causation
   - Example: High customer ratings may be a result of high sales (satisfied customers), not just a cause
   - Example: Footfall may be correlated with unmeasured factors like location quality

6. **Missing Variables**  
   - Store age/maturity
   - Competitor pricing
   - Local demographics (income, age, household size)
   - Marketing channel mix (digital vs. traditional)
   - Product category performance

---

## Why Multiple Regression is Recommended

### 1. Superior Explanatory Power

The multiple regression model's R² of 0.8144 means it explains **81.44%** of sales variation, compared to:
- Marketing alone: 16.72%
- Footfall alone: 73.63%
- Inventory alone: 1.31%

Even compared to the best simple model (Footfall), the multiple regression adds **+7.81 percentage points** of explanatory power.

---

### 2. Avoids Misleading Simple Correlations

**Example: Marketing Spend**

- **Simple regression:** Marketing coefficient = +2.50 (appears to generate $2.50 per dollar)
- **Multiple regression:** Marketing coefficient = +1.20 (true effect after controlling for footfall, inventory, etc.)

The difference (2.50 → 1.20) reveals that some of the simple marketing effect is actually due to correlated factors (stores with high marketing may also have better locations/higher footfall).

**Why this matters:** If leadership relied on the simple model, they might over-invest in marketing expecting $2.50 returns when the true effect is $1.20.

---

### 3. Quantifies Multiple Business Levers Simultaneously

Leadership doesn't just want to know "what drives sales?" — they want to know:
- "Should we increase marketing or improve inventory?"
- "Is investing in customer experience worth it?"
- "Which regions should we prioritize?"

The multiple regression answers all these questions in one model by showing:
- Marketing: +$1.20 per dollar
- Footfall: +$33.98 per visitor
- Inventory: +$2,887 per percentage point
- Customer Rating: +$11,105 per star
- South Region: +$21,978 vs. East

---

### 4. Regional Strategy Insights

The simple models don't account for regional differences. The multiple regression reveals:
- **South region** significantly outperforms East (+$21,978/month)
- **West region** also outperforms East (+$17,042/month)
- **North region** shows weak advantage (not statistically significant)

**Business Implication:** Prioritize South and West for expansion, marketing, and resource allocation.

---

### 5. Balanced Model (Not Overfitting)

**Adjusted R²** = 0.8102 (only 0.42 percentage points below R²)

This small gap confirms the model isn't overfitting by adding too many variables. Each variable genuinely contributes to explanatory power.

---

### 6. Most Variables Are Significant

5 out of 7 variables have p-values < 0.05:
- marketing_spend (p < 0.0001)
- footfall (p < 0.0001)
- inventory_availability_pct (p < 0.0001)
- customer_rating (p = 0.0254)
- region_South (p = 0.0030)
- region_West (p = 0.0094)

Only region_North (p = 0.2351) and the intercept (p = 0.0993) are non-significant, and they don't harm the model.

---

## Model Selection Summary

| Criterion | Simple (Marketing) | Simple (Footfall) | Simple (Inventory) | **Multiple Regression** |
|-----------|-------------------|-------------------|-------------------|------------------------|
| R² | 0.1672 | 0.7363 | 0.0131 | **0.8144** ✅ |
| Adjusted R² | - | - | - | **0.8102** ✅ |
| Controls for confounding | ❌ | ❌ | ❌ | ✅ |
| Multiple business levers | ❌ | ❌ | ❌ | ✅ |
| Regional insights | ❌ | ❌ | ❌ | ✅ |
| Statistical robustness | ⚠️ (1 var) | ⚠️ (1 var) | ⚠️ (1 var, weak) | ✅ (7 vars, 5 sig) |
| **Recommended?** | **No** | **Maybe** | **No** | **YES** ✅ |

---

## Conclusion

**Recommended Model:** Multiple Regression (7 variables)

**Why:**
- Highest explanatory power (81.44%)
- Controls for confounding variables
- Provides actionable insights across multiple business levers
- Reveals important regional differences
- Statistically robust (5/7 significant variables)
- High adjusted R² confirms no overfitting

**When to use Simple Models:**
- **Footfall model:** Quick forecasting when other data unavailable, or for quick "back-of-napkin" estimates
- **Marketing model:** Isolated marketing ROI analysis (with caveats about confounding)
- **Inventory model:** Generally not recommended for prediction

**Primary Use Case for Final Model:**
Sales forecasting, investment prioritization, regional strategy, and performance benchmarking.

---

**Prepared by:** Subjot Singh  
**Date:** June 27, 2026  
**Final Model R²:** 0.8144
