# HR analytics: workforce attrition dashboard

> **Portfolio summary:** Analysed a fictional workforce dataset of 240 records to explore attrition patterns by department, overtime, satisfaction and tenure.  
> **Key result:** Overall sample attrition is 15.0%; the analysis highlights group-level patterns for further investigation, not individual employee risk scores.

## Business question
What workforce patterns are associated with employee attrition, and what should HR investigate to improve retention?

## Executive summary
- Sample size: **240 synthetic employee records**
- Attrition cases: **36**
- Overall sample attrition rate: **15.0%**
- Highest department rate in this sample: **Sales**
- Lowest department rate in this sample: **Finance**

## Dashboard
![HR analytics dashboard](outputs/hr-analytics-dashboard.png)

## Four types of analytics
1. **Descriptive — what happened?** Count employees and calculate attrition rate across departments and groups.
2. **Diagnostic — why might it have happened?** Compare overtime, satisfaction and tenure patterns. These are associations in generated data, not proof of causes.
3. **Predictive — what may happen?** A future study could evaluate aggregate attrition forecasts with validated historical data and fairness/privacy review. This portfolio project does not create individual employee predictions.
4. **Prescriptive — what should be done?** Test team-level workload reviews, manager listening sessions and career-development check-ins, then measure whether outcomes improve.

## Findings to investigate
- Compare attrition rates for overtime versus non-overtime groups.
- Review satisfaction patterns alongside qualitative feedback.
- Check early-tenure onboarding and manager support.
- Investigate department-level differences with context such as role mix and local hiring conditions.

## Data and ethics
The CSV is synthetic and randomly generated for this portfolio exercise; it is not from an employer, public dataset or real HR system. Employee IDs are fictional. It contains no names, contact details, protected-class attributes or real employee records.

Do not use group-level patterns to make individual hiring, firing, promotion or compensation decisions. HR data can be sensitive: production use requires a lawful purpose, data minimisation, access controls, retention limits, transparency and human oversight.

## Limitations
The sample is small and artificial. It omits manager/team context, job family, performance, leave, engagement comments, hiring market and exit reasons. Rates can fluctuate with small group sizes. The analysis cannot establish causation or predict an individual's behaviour.

## Recommended next steps
1. Validate definitions and completeness with HR stakeholders.
2. Review patterns with managers and employee feedback, without identifying individuals.
3. Run a time-bound retention intervention in a pilot team.
4. Compare pre/post attrition and employee experience measures, while accounting for team size and seasonality.
