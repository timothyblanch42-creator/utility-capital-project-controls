# Week 1 | Can the crews deliver the January work plan?

**Timothy Blanch · Independent Power BI practice · SIMULATED DATA**  
Allow 45–60 minutes. You need Power BI Desktop on Windows and the extracted data/CrewPlan.csv file.

A utility planner is reviewing two weeks of capital work before the schedule goes to crew supervisors. The director sees spare hours across the district. Does every crew have enough time in the week its work is due?

Your earlier metering case examined how a systemwide rate could hide a problem in one area. Use the same technique here. Calculate a rate from totals, then inspect the individual crews and weeks behind it.

## 1. Read the schedule | 5 minutes

Open the CSV and identify what one row represents. Each row is one crew during one week. Each crew serves one capital project in this simplified plan. ProjectID stays with that project as the series moves into cost forecasting.

WeekStart is the Monday of the planning week. AvailableHours is regular labor capacity after known absences and other commitments. ScheduledHours is the labor demand assigned to this capital work. All hours are person-hours. For example, four available workers at 40 hours each provide 160 person-hours. A positive value for available minus scheduled means spare capacity. A negative value means a shortfall.

## 2. Load and check the data | 8 minutes

1. Extract the ZIP into a permanent project folder. In a blank Power BI Desktop report, choose Home > Get data > Text/CSV. Select data/CrewPlan.csv.
2. Choose Transform Data. Name the query CrewPlan. Confirm the first row contains the six column names. If the headers appear as Column1, Column2, and so on, choose Use First Row as Headers.
3. Set WeekStart to Date, AvailableHours and ScheduledHours to Whole Number, and the three remaining columns to Text. Confirm six records, three crews and two Mondays. Choose Close & Apply.
4. Save the report in your project folder as Utility_Resource_Scheduling.pbix.

## 3. Write four measures | 10 minutes

Select CrewPlan in the Data pane. Choose Modeling > New measure. Enter the first formula below and press Enter. Repeat for each remaining formula, creating a separate measure each time.

~~~dax
Scheduled Labor Hours = SUM(CrewPlan[ScheduledHours])
~~~

~~~dax
Available Labor Hours = SUM(CrewPlan[AvailableHours])
~~~

~~~dax
Remaining Hours = [Available Labor Hours] - [Scheduled Labor Hours]
~~~

~~~dax
Crew Load % = DIVIDE([Scheduled Labor Hours], [Available Labor Hours])
~~~

Select Crew Load % and set its format to Percentage with one decimal place. Use whole numbers for the hours. The percentage divides total demand by total capacity in the current selection. This gives a 160-hour crew more weight than a 120-hour crew.

## 4. Build the planner’s view | 12 minutes

1. Rename the report page Crew capacity. Add a card for Crew Load % and another for Remaining Hours. Title them Scheduled share of capacity and Hours remaining.
2. Add a matrix. Put Crew in Rows and WeekStart in Columns. In the field menu, select the date itself if Power BI selected Date hierarchy. Add Remaining Hours and Crew Load % to Values. Leave the totals on.
3. Add a slicer using WeekStart as the date itself. Choose a list or dropdown so you can select one Monday. Click January 4 and watch the cards update. Clear the slicer to restore both weeks.
4. Give negative Remaining Hours a red font using conditional formatting on that matrix value. Keep the minus sign visible so the exception is readable in a screenshot.

## 5. Check your results | 5 minutes

| Selection | Scheduled hours | Available hours | Remaining hours | Crew load |
|---|---:|---:|---:|---:|
| Both weeks, all crews | 820 | 880 | +60 | 93.2% |
| January 4, all crews | 432 | 440 | +8 | 98.2% |
| January 11, all crews | 388 | 440 | +52 | 88.2% |
| January 4, North Line | 184 | 160 | −24 | 115.0% |
| January 11, North Line | 128 | 160 | +32 | 80.0% |

If you see two January weeks combined into a single month, switch the matrix field from Date hierarchy to WeekStart. If the North Line row shows +8 with both weeks selected, that is its two-week total. Read the January 4 cell for the weekly shortfall.

## 6. Make a planning decision | 10 minutes

The CP-101 project lead says one 24-person-hour work package can move to January 11 if the supervisor confirms the crew and the milestone owner accepts the date. Civil has spare hours during the first week, but its crew performs different work. What would you propose at the scheduling meeting? Which assumption would you confirm before changing the plan?

Test your proposal without changing the baseline. In a spreadsheet, copy the CSV to CrewPlan_Scenario.csv. For North Line only, subtract 24 from January 4 and add 24 to January 11. Compare the revised demand with each week’s capacity. Save the original report and CSV for Week 2.

**Expected decision.** Propose moving that package with the same crew, subject to the two confirmations. North Line goes from 184 to 160 hours in the first week (100% load) and from 128 to 152 hours in the second (95% load, eight hours spare). Total planned work stays at 820 hours. This is a timing change. The data provide no basis for claiming cost savings. If the package must stay in week one, flag the 24-hour gap for the supervisor instead of assuming overtime.

## Portfolio checkpoint

Save the report with the baseline data. Capture the matrix with the slicer cleared and both weeks visible. In a portfolio README, add your screenshot, label the project SIMULATED DATA, and write three sentences in your own words. What made the district total look feasible? Which project and crew needed attention? What would you verify before moving the work? Keep the CSV, report, screenshot, and note together for the next exercise.

## Where the series goes

| Week | What you add to the same case | Portfolio evidence |
|---|---|---|
| 2 | Split work into assignments and keep capacity at one row per crew per week. | Model diagram and a check that capacity still totals 880 hours. |
| 3 | Add readiness dates and milestone dependencies. | An exception list that identifies which work can move. |
| 4 | Compare two crew schedules for a planning meeting. | GitHub case 1 with report, screenshot, data, and decision note. |
| 5 | Join project budgets to the same project IDs and load monthly actuals. | Budget-versus-actuals page with reconciliation. |
| 6 | Add open commitments and remaining uncommitted costs. | An estimate at completion that avoids counting commitments twice. |
| 7 | Test the cost and milestone impact of schedule changes. | Base and revised forecasts with explicit assumptions. |
| 8 | Present the decision across the three projects. | GitHub case 2 with a capital portfolio report and executive summary. |

Microsoft Learn references: [Load a text or CSV file](https://learn.microsoft.com/en-us/power-query/connectors/text-csv) · [Create measures in Power BI Desktop](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tutorial-create-measures).
