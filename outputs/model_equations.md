# Regression Model Equations

## Overview
This document presents all regression equations developed to predict monthly sales for retail stores, along with detailed interpretations of each coefficient and variable.

---

## Simple Regression Models

Simple regression models examine the relationship between monthly sales and individual predictor variables.

### Model 1: Marketing Spend

**Equation:**
```
Monthly Sales = 539,847.82 + 2.50 × Marketing_Spend
```

**Coefficients:**
- **Intercept (539,847.82):** Expected monthly sales when marketing spend is zero. This represents baseline sales driven by other factors like location, brand awareness, and existing customer base.

- **Marketing_Spend Coefficient (2.50):** For every $1 increase in marketing spending, monthly sales increase by approximately $2.50, assuming all other factors remain constant.

**Model Performance:**
- R² = 0.1672 (16.72%)
- P-value < 0.0001 (statistically significant)

**Business Interpretation:**
Marketing spend shows a positive relationship with sales (every dollar spent generates $2.50 in sales), but explains only 17% of sales variation. This indicates that while marketing matters, it's not the primary driver of sales performance. Other factors are more influential.

**Usefulness:**  
Moderately useful for understanding marketing ROI, but insufficient as a standalone predictor.

---

### Model 2: Footfall (Store Traffic)

**Equation:**
```
Monthly Sales = 307,914.95 + 56.76 × Footfall
```

**Coefficients:**
- **Intercept (307,914.95):** Expected monthly sales when footfall is zero (theoretical baseline, not realistic in practice).

- **Footfall Coefficient (56.76):** For every additional customer visiting the store, monthly sales increase by approximately $56.76.

**Model Performance:**
- R² = 0.7363 (73.63%)
- P-value < 0.0001 (highly significant)

**Business Interpretation:**
Footfall is the **strongest single predictor** of monthly sales, explaining 74% of sales variation. This makes intuitive business sense: more customers in the store directly translate to more purchases. Each customer contributes an average of ~$57 in sales.

**Usefulness:**  
Highly useful as a single-variable model. Strong candidate for forecasting and capacity planning.

---

### Model 3: Inventory Availability

**Equation:**
```
Monthly Sales = 461,639.48 + 2,480.91 × Inventory_Availability_Pct
```

**Coefficients:**
- **Intercept (461,639.48):** Expected sales when inventory availability is 0% (theoretical scenario).

- **Inventory_Availability_Pct Coefficient (2,480.91):** For every 1 percentage point increase in inventory availability (e.g., from 85% to 86%), monthly sales increase by approximately $2,481.

**Model Performance:**
- R² = 0.0131 (1.31%)
- P-value = 0.0406 (marginally significant at α=0.05)

**Business Interpretation:**
While statistically significant, inventory availability explains only 1.3% of sales variation. This low explanatory power suggests that inventory levels in this dataset are generally high enough not to be a major constraint. The relationship exists but is weak.

**Usefulness:**  
Limited usefulness as a standalone predictor. However, may still be important as a guardrail metric (low inventory can hurt sales even if average levels don't explain much variation).

---

## Multiple Regression Model (RECOMMENDED)

The multiple regression model combines several predictors to provide a more complete explanation of monthly sales.

### Final Model Equation

**Full Equation:**
```
Monthly Sales = 80,627.44 
                + 1.20 × Marketing_Spend
                + 33.98 × Footfall
                + 2,887.04 × Inventory_Availability_Pct
                + 11,104.99 × Customer_Rating
                + 8,661.45 × (if Region = North)
                + 21,977.86 × (if Region = South)
                + 17,042.22 × (if Region = West)
```

**Note:** If the store is in the East region, all region dummy variables = 0, so the regional effect is captured in the intercept.

---

### Coefficient Explanations

#### 1. Intercept: 80,627.44
**Meaning:** Expected monthly sales for a store in the **East region** (reference category) with:
- Zero marketing spend
- Zero footfall
- Zero inventory availability
- Zero customer rating

**Business Interpretation:**  
This is a theoretical baseline that isn't realistic in practice. In context, it represents the "floor" sales level before accounting for operational factors. The relatively low intercept indicates that the model relies heavily on the predictor variables to explain sales.

---

#### 2. Marketing_Spend: +1.20

**Meaning:** Holding all other variables constant, each additional dollar spent on marketing increases monthly sales by $1.20.

**Business Interpretation:**  
The marketing ROI is $1.20 per dollar spent when accounting for other factors. This is **lower** than in the simple regression ($2.50) because footfall, inventory, and other variables now explain some of the sales variation previously attributed solely to marketing.

**Statistical Significance:** p < 0.0001 (highly significant)

**Actionable Insight:**  
Marketing spend has a positive, statistically robust relationship with sales. However, the $1.20 return suggests diminishing returns or that marketing works partly through increasing footfall (correlation between variables).

---

#### 3. Footfall: +33.98

**Meaning:** Each additional customer visiting the store increases monthly sales by $33.98, holding other factors constant.

**Business Interpretation:**  
Footfall remains the **strongest operational driver** of sales even after controlling for marketing, inventory, ratings, and region. This is slightly lower than the simple regression coefficient ($56.76) because some of the footfall effect is now explained by correlated variables like marketing.

**Statistical Significance:** p < 0.0001 (highly significant)

**Actionable Insight:**  
Strategies to increase store traffic (location optimization, parking, accessibility, promotional events) should be top priorities. Every 100 additional monthly visitors = ~$3,400 in sales.

---

#### 4. Inventory_Availability_Pct: +2,887.04

**Meaning:** A 1 percentage point increase in inventory availability (e.g., 88% → 89%) increases monthly sales by $2,887.

**Business Interpretation:**  
Inventory availability has a much stronger effect in the multiple regression model (+$2,887) compared to the simple regression (+$2,481). This suggests that inventory matters more when footfall is high (interaction effect, though not explicitly modeled here).

**Statistical Significance:** p < 0.0001 (highly significant)

**Actionable Insight:**  
Maintaining high inventory levels is critical for capturing sales from existing foot traffic. Stockouts lose sales. Moving from 85% to 95% availability = ~$29K additional monthly sales.

---

#### 5. Customer_Rating: +11,104.99

**Meaning:** A 1-point increase in customer rating (e.g., 3.5 → 4.5 stars) increases monthly sales by $11,105.

**Business Interpretation:**  
Customer rating has a substantial impact on sales. Higher-rated stores attract more customers and likely have higher conversion rates and basket sizes.

**Statistical Significance:** p = 0.0254 (significant at α=0.05)

**Actionable Insight:**  
Investing in customer experience, service quality, and product quality pays off. Improving from 3.0 to 4.0 stars = ~$11K additional monthly sales per point.

---

### Dummy Variables: Region Effects

Dummy variables convert categorical variables (region) into binary (0/1) indicators for regression. We use **East as the reference category** to avoid multicollinearity (the "dummy variable trap").

**Reference Category:** East  
**Included Dummies:** North, South, West

**How to Interpret:**
- If a store is in the **East** region: All region dummies = 0, so no regional adjustment is made (effect absorbed in intercept).
- If a store is in **North:** Add +$8,661.45 to predicted sales.
- If a store is in **South:** Add +$21,977.86 to predicted sales.
- If a store is in **West:** Add +$17,042.22 to predicted sales.

---

#### 6. Region_North: +8,661.45

**Meaning:** North region stores generate $8,661 more in monthly sales compared to East region stores, holding all other factors constant.

**Statistical Significance:** p = 0.2351 (NOT significant at α=0.05)

**Business Interpretation:**  
The North region shows higher sales than East, but the difference is not statistically reliable. This could be due to:
- Small sample size in North region
- High variability within North stores
- North effect captured by other variables (e.g., higher footfall in North)

**Actionable Insight:**  
Treat with caution. North may have slightly better performance, but evidence is weak.

---

#### 7. Region_South: +21,977.86

**Meaning:** South region stores generate $21,978 more in monthly sales compared to East region stores, holding other factors constant.

**Statistical Significance:** p = 0.0030 (highly significant)

**Business Interpretation:**  
South region has a strong, statistically robust sales advantage over East. This could be due to:
- Demographics (higher income, larger households)
- Less competition
- Cultural preferences favoring this retail format
- Better brand penetration in South

**Actionable Insight:**  
South region is a high-performing market. Prioritize new store openings, marketing investments, and inventory allocation in the South.

---

#### 8. Region_West: +17,042.22

**Meaning:** West region stores generate $17,042 more in monthly sales compared to East region stores, holding other factors constant.

**Statistical Significance:** p = 0.0094 (significant at α=0.05)

**Business Interpretation:**  
West region also outperforms East, though not as strongly as South. This suggests favorable market conditions in the West as well.

**Actionable Insight:**  
West is a solid market, performing better than East but not quite at South levels.

---

## Why the Multiple Regression Model is Recommended

### Model Performance Comparison

| Model | R² | Adjusted R² | Variables |
|-------|------|-------------|-----------|
| Simple (Marketing) | 0.1672 | - | 1 |
| Simple (Footfall) | 0.7363 | - | 1 |
| Simple (Inventory) | 0.0131 | - | 1 |
| **Multiple Regression** | **0.8144** | **0.8102** | **7** |

### Reasons for Selection

1. **Highest Explanatory Power**  
   The multiple regression model explains 81.44% of sales variation, compared to 73.63% for the best simple model (Footfall). This additional 8% is meaningful for business forecasting.

2. **Controls for Confounding**  
   Simple regressions can be misleading because variables are correlated. For example, stores with high footfall may also have higher marketing spend. The multiple regression isolates the independent effect of each variable.

3. **Actionable Insights Across Levers**  
   The model quantifies the impact of multiple business levers (marketing, inventory, ratings, location) simultaneously, allowing leadership to prioritize investments.

4. **Regional Differences Captured**  
   The model identifies that South and West regions significantly outperform East, which wouldn't be visible in simple models.

5. **Strong Adjusted R²**  
   Adjusted R² (0.8102) accounts for the number of variables, confirming that the model isn't just "overfitting" by adding predictors.

6. **Statistical Robustness**  
   Five out of seven variables are statistically significant (p < 0.05), and the two non-significant ones (intercept, region_North) don't harm the model.

---

## Dummy Variable Approach Summary

### Why Use Dummy Variables?

Regression requires numerical inputs, but **region** and **store_type** are categorical (text labels). Dummy variables convert categories into binary (0/1) indicators that regression can process.

### Example: Region

Original variable: `region = {East, North, South, West}`

**Dummy encoding:**
- `region_North = 1` if North, `0` otherwise
- `region_South = 1` if South, `0` otherwise
- `region_West = 1` if West, `0` otherwise

**East is the reference category** (all dummies = 0 when region = East).

### Why Drop One Category (Reference Category)?

**The Dummy Variable Trap:**  
If we include all four regions as dummies (East, North, South, West), they would be perfectly collinear with the intercept:
```
East + North + South + West = 1 (always)
```

This creates mathematical redundancy (the "dummy variable trap"), making the regression unsolvable or producing nonsensical coefficients.

**Solution:**  
Drop one category (East) as the **reference category**. Its effect is captured in the intercept. All other region coefficients are interpreted *relative to East*.

---

## Final Model Recommendation

**Selected Model:** Multiple Regression with 7 variables (4 continuous + 3 regional dummies)

**Use Cases:**
- **Sales Forecasting:** Predict next month's sales based on planned marketing, expected footfall, inventory levels, and ratings.
- **Investment Prioritization:** Compare the ROI of increasing marketing vs. improving inventory vs. enhancing customer experience.
- **Regional Strategy:** Identify high-potential regions (South, West) for expansion and resource allocation.
- **Performance Benchmarking:** Use residual analysis to identify underperforming stores that should be investigated.

**Limitations:**
- Model explains 81% of variation — 19% is due to unmeasured factors (competition, seasonality beyond holiday flag, store size, etc.).
- Assumes linear relationships (may not hold at extremes).
- Based on 320 observations (4 months × 80 stores) — seasonal patterns may not be fully captured.
- Correlation ≠ causation (see Final Recommendation document for details).

---

**Prepared by:** Subjot Singh  
**Date:** June 27, 2026  
**Model R²:** 0.8144  
**Recommended for:** Sales forecasting, investment prioritization, regional strategy
