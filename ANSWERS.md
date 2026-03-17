## Q1: Partial Transcripts vs Final Query

```md
I would start lightweight processing on partial transcripts but delay heavy database queries until the final transcript is received. Partial transcripts can be used to detect intent early and preload relevant data in the background, improving response latency. However, they are often inaccurate or incomplete, which can lead to unnecessary or incorrect queries if used directly.

To balance this, I would implement a two-stage approach: early intent prediction using partial data and final confirmation using the complete transcript before committing to expensive operations. This reduces latency while maintaining accuracy.

The tradeoff is between speed and correctness. Acting too early risks incorrect decisions, while waiting too long increases response time. A hybrid approach provides the best balance.

#Q2: Knowledge Base Risks
One issue is the accumulation of incorrect or low-quality solutions. A CSAT score of 4 or higher does not guarantee correctness, especially if the user is satisfied with a temporary workaround. Over time, this can degrade the knowledge base quality. To prevent this, I would introduce periodic human review and validation of auto-added entries.

Another issue is bias toward frequent issues, causing rare but critical problems to be underrepresented. This can lead to poor handling of edge cases. To mitigate this, I would track issue diversity and ensure coverage across different problem categories, possibly with weighting or manual curation.

Both solutions ensure long-term reliability and prevent silent degradation of system performance.

#Q3: Angry Customer Scenario
The AI first detects strong negative sentiment and repeated complaints, along with a cancellation intent. Based on the escalation rules, it immediately decides to escalate to a human agent.

Before escalation, the AI responds empathetically: "I'm really sorry you've had this experience. I understand your frustration and will connect you to a specialist right away."

It also gathers context such as past complaints, duration of outage, and account details, and passes this structured information to the human agent. This ensures the customer does not need to repeat their issue.

The system prioritizes fast escalation and emotional acknowledgment over automated troubleshooting in this case.

#Q4: Most Important Improvement
The most impactful improvement would be adding a feedback-driven learning loop for the escalation engine. Currently, rules are static and may not adapt to changing customer behavior or system performance.

I would implement a system that tracks outcomes (resolution success, CSAT, escalation effectiveness) and uses this data to adjust thresholds or prioritize rules dynamically. For example, if low-confidence cases are often resolved successfully, the threshold could be tuned.

This could be built using simple analytics initially and later enhanced with machine learning models. Success would be measured by improved resolution rates, reduced unnecessary escalations, and higher CSAT scores.

This makes the system adaptive and continuously improving rather than static.