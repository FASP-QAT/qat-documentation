---
id: fc-consumption
title: "3. Consumption-Based Forecast"
sidebar_label: "3. Consumption-Based Forecast"
sidebar_position: 3
---

# 3. Consumption-Based Forecast


Consumption-based forecasts, which are based on historical consumption data are most useful in mature, stable programs that have a full supply of planning units and reliable data. This method can be the most reliable predictor of future consumption if the future use is predicted to be very similar to the past. Thus, a user must be able to extrapolate historical data (ideally, 24+ months of monthly actual consumption data is available) and the data must be a series of data over time (i.e. actual **adjusted monthly** consumption).

There are four basic components for a consumption forecast:

<div style={{ textAlign: 'center', margin: '20px 0', fontFamily: 'serif', fontSize: '1.2em', fontStyle: 'italic' }}>
  Forecast ≅ Base + Trend + Season + Random
</div>

Different extrapolation models will utilize different statistical methods to estimate these different components and produce a forecast. In QAT, users will follow three steps to produce a consumption-based forecast:

1. **[Import/input](#a1-importinputting-actuals)** actual consumption data. This can be done by importing data from the QAT Supply Planning module or inputting data manually.
2. **[Adjust](#a2-adjustments)** actual consumption data by adding reporting rate and stockouts, and/or interpolating missing data.
3. **[Extrapolate](#a3-extrapolation)** actual consumption data to produce a forecast. QAT has five different extrapolation methods to choose from: Moving Averages, Semi-Averages, Linear Regression, Triple Exponential Smoothing (TES, Holt-Winters), and Auto-Regressive Integrated Moving Average (ARIMA).

## A. Import from QAT Supply Plan

There are two ways a user can add actual consumption data to their program:
1. Importing actual consumption data from an existing program in the QAT Supply Planning module, or
2. Manually input data in the “Data Entry and Adjustments” screen in the QAT Forecasting module

**Steps for Importing Data from the QAT Supply Planning module:**
1. Navigate to the "Consumption-Based Forecast" -> "Import from QAT Supply Plan" screen
2. Choose the Forecast Program, Range of Actual Consumption data to import, the Supply Plan program and then the Supply Plan version. Note: only forecast programs that have been ***downloaded*** to the user’s local computer will be available in the dropdown for “Forecast Program.” See [Download/Delete Program](06-managing-programs-and-versions.md#download-or-delete-program) for how to download a program to the local computer.
3. Users will then map the Supply Plan Planning Unit to the Forecasting Planning Unit. Note: *only planning units that have been added to the Forecast Program in the "Update Planning Units" screen and for which we have checked the checkbox for consumption forecast will be available in the dropdown for "Forecast Planning Unit."* See Forecasting Module [Planning Units](10-forecasting-module-program-data.md#d-planning-units) for how to add planning units to a forecast program.
4. Choose "Do not import" in the drop down for any PUs that do not automatically match. In case you have a lot of PUs and you want to select "Do not import" for all the unmapped one you can check the box 'Do not import all unmapped planning units'

     <div style={{ margin: '20px 0' }}>
     <img src={require('@site/static/img/media/image239.png').default} alt="Figure 157: Step 1 for Importing Actual Consumption Data from the Supply Planning Module" style={{ width: '100%' }} />
     <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 157: Step 1 for Importing Actual Consumption Data from the Supply Planning Module</p>
     </div>

5. Users choose which region should be imported into the forecast program and also provide information on the % of the actual consumption that should be imported into the forecast program

     <div style={{ margin: '20px 0' }}>
     <img src={require('@site/static/img/media/image240.png').default} alt="Figure 158: Step 2 for Importing Actual Consumption Data from the Supply Planning Module" style={{ width: '100%' }} />
     <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 158: Step 2 for Importing Actual Consumption Data from the Supply Planning Module</p>
     </div>

6. The last step will allow users to double-check the supply plan actual consumption data to make sure they are importing the correct unit of measure and months of data. If the data already exists in the forecast program, it will be <span style={{ backgroundColor: '#FFFF00' }}>highlighted yellow</span>. If a user imports data that is highlighted yellow, this new import will override the data that already exists in the forecast program. Users can manually uncheck the months of data not to import, if desired.

     <div style={{ margin: '20px 0' }}>
     <img src={require('@site/static/img/media/image241.png').default} alt="Figure 159: Step 3 for Importing Actual Consumption Data from the Supply Planning Module" style={{ width: '100%' }} />
     <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 159: Step 3 for Importing Actual Consumption Data from the Supply Planning Module</p>
     </div>

7. Click “Import.”

### 1. Inputting Data

**Steps for Inputting Actual Consumption Data Manually**
1. Navigate to the "Consumption-Based Forecast" -> "Data Entry and Adjustments" screen.
2. Select the forecast program and the desired review period. By default, QAT pre-selects a date range of 36 months prior to the start of the forecasting period. A non-editable table and all products related to this forecast program are displayed, along with their adjusted consumption data if you have previously entered that data; otherwise, you will see <span style={{ backgroundColor: '#FFFF00' }}>yellow cells</span> indicating that no consumption data has been entered. By default, the products and consumption are shown in planning units. The user can also expand each row of the table to display the consumption by region, if managing a multi-region program.

     <div style={{ margin: '20px 0' }}>
     <img src={require('@site/static/img/media/image242.png').default} alt="Figure 160: Top Table in Data Entry & Adjustments Screen" style={{ width: '100%' }} />
     <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 160: Top Table in Data Entry & Adjustments Screen</p>
     </div>

3. On the top table, click on a planning unit to display the detailed data table below for that planning unit. The detailed data table will have a section for each region in your program.
4. The detailed data table allows users to add, edit, adjust, or delete historical consumption records.

   a. If you would like to enter data manually, enter the historical consumption for each region and month in the ‘Actual Consumption’ row.

   b. If you have imported data from QAT, you will see your imported historical consumption in the ‘Actual Consumption’ row.

        <div style={{ margin: '20px 0' }}>
        <img src={require('@site/static/img/media/image243.png').default} alt="Figure 161: Manual Data Entry Table for Actual Consumption" style={{ width: '100%' }} />
        <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 161: Manual Data Entry Table for Actual Consumption</p>
        </div>

   c. By default, data is assumed to be entered in the Planning Unit. However, the user can specify the appropriate unit for the detailed data by clicking on the “change” link under the Planning Unit name and in the subsequent pop-up, choosing to enter data using the planning unit, the forecasting unit quantities (applying a realm-managed conversion factor) or another user-entered unit (and conversion factor).

        <div style={{ margin: '20px 0' }}>
        <img src={require('@site/static/img/media/image244.png').default} alt="Figure 162: Button for Changing How Data is Manually Entered for Actual Consumption" style={{ width: '100%' }} />
        <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 162: Button for Changing How Data is Manually Entered for Actual Consumption</p>
        </div>

        <div style={{ margin: '20px 0' }}>
        <img src={require('@site/static/img/media/image245.png').default} alt="Figure 163: Pop-up for Choosing How Data is Entered" style={{ width: '100%' }} />
        <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 163: Pop-up for Choosing How Data is Entered</p>
        </div>

5. Once a user enters data in the “Actual Consumption” row in the bottom data table, click “Submit” in order to save the entries and visualize them in the graph.

   a. Users can also copy & paste data from an excel or other tabular formats into the “Actual Consumption” row.

        <div style={{ margin: '20px 0' }}>
        <img src={require('@site/static/img/media/image246.png').default} alt="Figure 164: Graphical Display of Manually Entered Actual Consumption Data" style={{ width: '100%' }} />
        <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 164: Graphical Display of Manually Entered Actual Consumption Data</p>
        </div>

## B. Data Entry & Adjustment

**Purpose:** Enable users to prepare historical consumption data before moving on to the 'Extrapolation' screen. Historical actual consumption can be quantities sold, quantities dispensed to user, or quantities issued by storage facilities. On this screen, users can adjust historical consumption data that has been either manually entered on this screen or that has been imported from a QAT supply plan program (if you desire to import, please proceed first to the 'Import from QAT Supply Plan' screen).



**Using this screen:**

### 2. Adjusting Data
1. There are three ways to adjust the data:

   a. **Adjust for under-reporting:** The default value is 100% reporting every month. The user can change this to the correct value. QAT will calculate the adjusted consumption due to underreporting. The calculation assumes that facilities that did not report any consumption had the same consumption rate as the ones that did.

   b. **Adjust for stockouts:** For imported data, the number of stockout days is pulled in from the QAT supply plan program, if data is collected. The default value for stock out days is zero days (product assumed always in stock). The user can change this to the correct value and QAT will calculate the adjusted consumption due to stockouts. The calculation assumes that the days the product was stocked out would have had the same consumption rate as the rest of the time the product was in stock. The default value for number of days in a month are based on the calendar days, but users can adjust the number of days used for the stock out calculation in 'Update Version Settings'.

      **_Stack Out Rate = Stocked Out (days)/ (# of Days in Month)._**<br/>
      **_Adjusted Consumption = Actual Consumption / Reporting Rate / (1 - Stack Out Rate)_**

      For example, for a given month, a product had a consumption of 1,000 units, was out-of-stock for 5 out of 31 days in the month and the reporting rate was 98%:

      **_Stack Out Rate = 5 days stocked out / 31 days in a month = 16.1%:_**<br/>
      **_Adjusted Consumption = 1,000 units / 98% Reporting / (1 - 16.1%) = 1,217 units._**

   c. **Adjust for missing values:** Click the green 'Interpolate' button in the middle right of the screen to search for periods where the consumption value is blank and replace them with an interpolated value. QAT interpolates by finding the nearest values on either side (before or after the blank), calculates the straight line in between them and uses that straight-line formula to calculate the value for the blank(s). Note that QAT will not interpolate for months where actual consumption is zero. QAT will only interpolate if there is at least one data point before and one data point after the blank value(s). Mathematically:

      - Where x’s represent months, and y’s represent actual consumption,

      - Where known data values are (x0 , y0) and (x1 , y1)

      - Where any unknown data values are (x, y)

      - The formula for the interpolated line is:

  <div style={{ margin: '20px 0' }}>
     <img src={require('@site/static/img/media/image247.png').default} alt="Figure 162: Formula for Interpolation" style={{ width: '100%' }} />
     <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 162: Formula for Interpolation</p>

     <img src={require('@site/static/img/media/image248.png').default} alt="Figure 162: Formula for Interpolation" style={{ width: '100%' }} />
     <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 162: Formula for Interpolation</p>
     
     </div>

2. Use Detailed Data table to review the adjusted consumption
3. Click ‘Submit’ to save any entered/adjusted data. Once the adjustments are saved, the Graph will update (note that it is required to click Submit for this to happen)
4. Repeat steps 1-3 for each planning unit that needs to be adjusted.

## C. Extrapolation

**Purpose:** Enable users to create a forecast by identifying trends and seasons from historical time series data entered by the user in the ‘Data Entry and Adjustment’ screen. Several statistical extrapolation options are available and will be described below. Extrapolations from consumption data are made on a planning unit-by-planning unit basis.



**Using this screen:**

### 2. Adjusting Data

**1) Getting started on extrapolation:**

   - Before you use this screen, please ensure you have completed the ‘Data Entry and Adjustment’ screen for each planning unit and region you would like to extrapolate

   - Use the filters at the top of this screen to select the planning unit, region to extrapolate, and date range for historical data to utilize.

   - The user may select one -or several of the extrapolation methods available in QAT, as appropriate to the general consumption pattern and available data, as will be discussed below. See sections 2-4 below for an explanation of the extrapolation methods and how to best choose methods for your forecast.

   - Note that changes in this screen are optional – QAT automatically applies the default extrapolation parameters to all planning units after the Adjustments screen has been completed. The user then makes the final forecast selection in the [Compare and Select screen](12-forecasting-module-reports-and-outputs.md#9a-compare-and-select).

### 1. Extrapolation Methods

   Forecast methods in QAT are organized from simple to sophisticated.

   a. **Moving Average:** Moving average is an average that moves along time, dropping older data as it incorporates newer data. For QAT to calculate the moving average, enter the number months in the past that you would like to use in the calculation of the average. The user may select any positive integer for this field. Entering 5 for example would mean that the projection for the next month in the series would be the average of the preceding five months’ consumption. This method is most useful for short-term forecasts and is sensitive to trends. It is not appropriate for seasonal data

   b. **Semi-Averages:** Semi-average estimates trends based on two halves of a series. QAT divides the actual data into two equal parts (halves) and the arithmetic mean of the values of each part (half) is calculated as the ‘y’ values of two points on a line. The slope of the trend line is determined by the difference between these ‘y’ values over time as defined by the difference of the midpoints of the two halves of the series, or ‘x’ values, of the points. This method is sensitive to trends and useful for short- and medium-term forecasts but is not appropriate for seasonal data.

   c. **Linear Regression:** Linear regression models the relationship between two variables by fitting a linear equation to observed data. Confidence interval: between 0% and 100% (exclusive) e.g., 90% confidence level indicates 90% of possible future points are to fall within this radius from prediction represented by the regression line. This method is not appropriate for seasonal data.

   d. **Triple Exponential Smoothing (Holt-Winters):** In statistics, different types of smoothing are used to filter out the noise so that we can see patterns in a time series dataset more clearly. Exponential smoothing uses older data at exponentially decreasing weights over time. Smoothing parameters in exponential smoothing are set between 0 and 1, with values close to 1 favoring recent values and values close to 0 favoring older values. Users utilizing triple exponential smoothing can choose four parameters:

      - alpha, applies to the level or baseline of the dataset. Higher alpha values give more weight to the more recent data. The QAT default parameter for alpha is 0.2

      - beta, determines how strongly recent trends should be valued as compared to older trends. The QAT default parameter for beta is 0.2.

      - gamma, reflects the seasonal component of the forecast. Seasonal generally refers to repeating patterns within a year. The higher the gamma, the more weight will be applied to the most recent seasonal component of the data. The QAT default parameter for gamma is 0.2.

      - Confidence interval: between 0% and 100% (exclusive) e.g. 90% confidence level indicates 90% of future points are to fall within this radius from prediction. The QAT default confidence interval is 85%.

      QAT will only calculate TES forecasts for datasets with 24 or more months of data.

   e. **ARIMA:** ARIMA or autoregressive integrated moving average enables two statistical models designed for stationary time series to be integrated and applied to non-stationary time series, that is, time series that have trends or seasons. It is often applied to short term forecasts. “Auto-regressive” means each point in the regression is influenced by its previous values and "moving average" implies that each point is an average, a linear combination of one or more adjacent points. Both the auto-regression and the moving average are "integrated" together to fit a best model for the series through differencing, or literally using the difference between points on a time series for the analysis instead of the raw values. ARIMA models have three parameters:

      - p or AR (lag order): the number of lag observations in the model. The QAT default parameter for p is 0.

      - d or I (degree of differencing): the number of times that the raw observations are differenced. This value is normally 1 (if there is a trend) or 0 (no trend). Other higher values are possible but not expected. The QAT default parameter for d is 1.

      - q or MA (order of the moving average): the size of the moving average window or the number of differenced observations to be averaged. The QAT default parameter for q is 1.

      - Confidence interval: between 0% and 100% (exclusive) e.g. 90% confidence level indicates 90% of future points are to fall within this radius from prediction. The QAT default confidence interval is 85%.

      The ARIMA calculation may be either seasonal or non-seasonal, based on the user’s choice and understanding of their data and expectations of whether or not consumption of a particular product is subject to seasonal influences. QAT’s default selection is for seasonal ARIMA. QAT will only calculate ARIMA forecasts for datasets with 13 or more months of data.

**3) Which extrapolation method should I use?**

   Below are some considerations for selecting a forecast method. Forecast methods in QAT are organized from simple to sophisticated. In general,

   - More sophisticated models are more sensitive to problems in the data
   - If you have poorer data (missing data points, variable reporting rates, &lt;12 months of data), simpler forecast methods like moving averages are likely more useful.

   The choice of extrapolation method depends on the expected pattern in the data. Some typical patterns include:

   - Stationary, where the range of observed values over time hover around an average. Models applied to such datasets may include:

     - Moving Average
     - ARIMA (non-seasonal)

   - Trending with no seasonal component, where the observed values have an increasing or decreasing trend. Models applied to such datasets may include:

     - Semi-averages
     - Linear Regression

   - Trending and Seasonal, where the observed values in a dataset have both trend and seasonal components. Models applied to such datasets may include:

     - ARIMA (seasonal)
     - Triple Exponential Smoothing (Holt-Winters)

   - Seasonal without trend, where the observed values have a seasonal component but no trend. Models applied to such datasets may include:

     - Triple Exponential Smoothing (Holt-Winters)

   The models suggested here are neither exhaustive nor exclusive. QAT enables the user to apply a variety of extrapolation methods and then to compare them using best fit or forecast error metrics.
   The second step is to consider whether the forecast values are expected to reflect closely the historical patterns in your data and so whether you will use the error metrics to inform your selection. When choosing an output, (whether by disregarding the error metric or not) it will be important to document your rationale for doing so to inform discussions or reviews of your forecast and to help future forecasters to support their decisions.

**4) How do I interpret errors? <sup>1</sup>**

   QAT automatically calculates forecast error metrics using several methods. These include:

### 2. Forecast Error Metrics

- **MAPE (Mean Absolute Percentage Error):** can be interpreted as the average percentage difference between predictions and their intended targets in the dataset. For example, if MAPE is 15% then your predictions are on average 15% away from the actual values.

     - MAPE = [(1/No. of Observations) * ∑ (|(actual – forecast)|/actual)] x 100

   - **WAPE (Weighted Absolute Percentage Error):** WAPE is an appropriate metric for when the dataset used has low or intermittent values. A WAPE percentage of 5 means that the forecast was off by 5% over the entire dataset for a certain evaluation period. Depending on the use case, it is recommended to choose a model that gives the least WAPE value.

     - WAPE = [ (∑n | (actual – forecast) | / ∑ n (actuals)] x 100

   - **RMSE (Root Mean Squared Error):** RMSE can be interpreted as the average error that the model’s predictions have in comparison with the actual, with extra weight added to larger prediction errors. Generally, the closer RMSE is to zero, the more accurate the model.

     - RMSE = sqrt [∑n (actual – forecast)2] / No. of observations

   - **MSE (Mean Squared Error):** MSE is the aggregated mean of the squared difference between the actuals and predictions. Large errors are highlighted due to this squaring. MSE is useful when working on models where occasional large errors must be minimized. Generally, the closer it is to 0, the more accurate the model.

     - MSE = ∑ n [(actual – forecast)2] / No. of Observations)

 - **R2 (the squared correlation between the dependent variable and the fitted values):** R2 = 1 – [sum squared regression (SSR) / total sum of squares (SST)], where the sum squared of the residuals for the regression (SSR) is the sum of its residuals squared, and the total sum of squares (SST) is the sum of the distance the data is away from the mean, all squared. The R2 value is always a number between 0 and 1. R2 is a measure the fit of a regression line to a series of historical observations with values closer to 1 indicating a stronger correspondence between the actual and predicted (regression model) values. It is not a measure of error and should not be used by itself to assess the fitness of a prediction, but in combination with other error metrics and the user’s knowledge of the program.

     - R2 = 1 – [sum squared regression (SSR) / total sum of squares (SST)]

   Apart from R2 the lower the score, the more closely the forecast method result fits the historical data. In models where historical patterns in a data set are expected to be reflected in the future values, a low error value could be used to help select a preferred extrapolation method, and QAT will highlight these best fits in a table. However, if substantial changes which do not fit the historical data are anticipated, the best fit extrapolation may not be the most appropriate forecast to select. 
   
   To make the best selection between extrapolation methods for your purpose, before reviewing error metrics, the most important thing is first understanding which method of extrapolation is most appropriate for the expected pattern in the data.

<hr />
<p style={{ fontSize: '0.85em' }}><sup>1</sup> <a href="https://stephenallwright.com/mse-vs-mae/" target="_blank">https://stephenallwright.com/mse-vs-mae/</a>; <a href="https://www.obviously.ai/post/introducing-wape" target="_blank">https://www.obviously.ai/post/introducing-wape</a></p>

### 3. Optimization

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image249.png').default} alt="Figure 165: Optimize TES & ARIMA Link" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 165: Optimize TES & ARIMA Link</p>
  </div>

As described in [Extrapolation](#extrapolation), QAT offers the users multiple extrapolation options including TES and seasonal and non-seasonal ARIMA. Users are free to use the QAT defaults or to enter alternative forecasting parameters with the intention of reducing the error metrics thereby increasing the correspondence between the forecast method outputs the real datapoints in the historical data period. If the user is working online, QAT can optimize the TES and ARIMA parameters by iterating, calculating the RMSE of each iteration, and selecting the parameters that produce the lowest RMSE.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image250.png').default} alt="Figure 166: Optimizing TES & ARIMA Pop-up" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 166: Optimizing TES & ARIMA Pop-up</p>
  </div>

For TES, QAT calculates 125 iterations of the forecast, testing each of the alpha, beta and gamma parameters in combination with the following values: 0, 0.2, 0.4, 0.8 and 1. Whichever of the 125 combinations for a given product produces the result with the lowest RMSE will be displayed in the extrapolation screen.

For ARIMA or seasonal ARIMA, QAT calculates 24 iterations of the forecast, testing each of the p, d and q parameters in combination, using the following values:

- p: 0 or 1
- d: 0, 1 or 2
- q: 0, 1, 2 or 3

Whichever of the 24 combinations for a given product produces the ARIMA result with the lowest RMSE will be displayed in the extrapolation screen.

**Note:** **Statistics are not magic. The underlying assumption for all these methods of extrapolation are that trends and patterns in the historical data will continue into the future. Therefore, low error metrics do not necessarily guarantee a better forecast.**

### 4. Bulk Extrapolation

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image251.png').default} alt="Figure 167: Bulk Extrapolation Link" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 167: Bulk Extrapolation Link</p>
  </div>

In the QAT extrapolation screen, the user can compare the outputs of the various extrapolation methods both graphically and in an output table, product by product. This allows the user to deselect extrapolation methods that they feel do not apply to a given product to limit the options in the [Compare and Select screen](12-forecasting-module-reports-and-outputs.md#9a-compare-and-select) to only those the user chooses to display.

  <div style={{ margin: '20px 0' }}>
  <img src={require('@site/static/img/media/image252.png').default} alt="Figure 168: Bulk Extrapolation Pop-up" style={{ width: '100%' }} />
  <p style={{ fontSize: '0.85em', fontStyle: 'italic', marginTop: '8px', textAlign: 'center' }}>Figure 168: Bulk Extrapolation Pop-up</p>
  </div>

If the user would prefer to send all of the outputs of the available extrapolation methods for more than one product directly to the Compare and Select screen, the user can select bulk extrapolation. From the Bulk Extrapolation pop-up window, the user may then select an historical date range from which to extrapolate the forecast (only one date range per bulk extrapolation), whether to apply seasonality to their ARIMA calculation, which planning units and regions (if regional data are used) to include in the bulk extrapolation and whether or not to optimize ARIMA and TES parameters for the extrapolation.

After running the bulk extrapolation, all results can be viewed in the Extrapolation Screen, the Compare and Select Screen and the Forecast Summary (regional) Screen dropdown box. The user may select their preferred extrapolation method from either the Compare and Select Screen or the Forecast Summary (regional) Screen.

Bulk extrapolation in QAT is particularly useful when working with a large set of products for which timely, complete and accurate consumption data is available for 12 or more months.

