---
id: fc-dashboard
title: "1. Dashboard"
sidebar_label: "1. Dashboard"
sidebar_position: 1
---

# 1. Dashboard


<div style={{ display: 'flex', gap: '20px', alignItems: 'flex-start' }}>
  <div style={{ flex: 1 }}>
    A forecast is an estimate/prediction of the quantities of products to be consumed/utilized by clients or consumers over a future period of time. In QAT, the forecast process is generally conducted in a specific order (see Figure to the right).<br/><br/>
    First, set up a program using Update Program Info or select a previous program using Download or Delete Program. After downloading the program, add information on the forecast period, threshold (%), products, and other program settings in the Update Version Settings and Updating Planning Unit screens. In QAT, users can either create forecasts by designing forecasting trees (tree-based forecast) or by leveraging historical consumption (consumption-based forecast) to reach a final forecast. For each product, choose consumption or tree methodology, or both!<br/><br/>
    Consumption-based forecasts are most useful in mature, stable programs that have a full supply of products and reliable data. This method can be the most reliable predictor of future consumption if future use is predicted to be very similar to the past. Ideally, 24+ months of monthly actual consumption data is available. If the necessary data for a consumption-based forecast is not available or not helpful in predicting future consumption, conduct a tree-based forecast, which flexibly accommodates all other forecast methods, such as morbidity, services, and demographic methods. Users can specify changes over time in a tree, either by directly specifying the rate of change or extrapolating from past data.<br/><br/>
    Once the various forecasts have been created, users can navigate to the Forecast Analysis and Outputs section to view and compare forecasts, and select the final forecast.
  </div>
  <div style={{ width: '220px', flexShrink: 0, textAlign: 'center' }}>
    <img src={require('@site/static/img/media/image234.png').default} alt="QAT Forecasting High-level Process Flow" style={{ width: '100%' }} />
    <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px' }}>Figure 156: QAT Forecasting High-level Process Flow</p>
  </div>
</div>

