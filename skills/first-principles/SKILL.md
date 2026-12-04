---
name: first-principles
description: Use when asked for first-principles thinking (第一性原理), to explain how something works from basic concepts, or to revisit a stuck architecture, product, process, or cost decision where an inherited assumption could change the outcome. Skip routine work and straightforward fixes with known solutions.
license: MIT
metadata:
  version: "1.0.0"
---

# First Principles

Find the assumption most likely to change the decision. Build from facts and constraints you can check, and compare solutions using evidence that can distinguish them. Match the depth to the decision's impact, reversibility, and cost of verification.

## When to use it

| Situation | Starting question |
| --- | --- |
| Business innovation | What business models follow from customer value, revenue, and costs? |
| Starting a business | What do customers need, and what behavior would confirm it? |
| Software architecture | Which components satisfy an actual requirement? |
| AI agent workflows | Which steps require model judgment, and how much coordination does the work need? |
| Cost reduction | Which costs are necessary, and what can change them? |
| Product design | What outcome does the user need in this situation? |
| Operations | What does each step contribute? |
| Complex problems | Which mechanisms could explain the symptoms? |
| Learning | What basic concepts and conditions explain how this works? |
| Major decisions | Which inherited assumptions could change the choice? |

## When to take a lighter approach

- Use a proven solution when its conditions match the problem.
- Follow the established procedure for repeated work, and follow applicable safety standards and requirements.
- Use a reliable rule of thumb when a decision is urgent and there is a suitable one.
- If essential facts are missing, gather the ones that matter most or give a conditional answer.
- For a small improvement with a known cause, make the targeted change and verify its effect.

## Analyze a decision

1. **Define the outcome.** Say what has to work, how to tell, and which constraints apply. Treat the current implementation as one way to achieve the outcome.
2. **Separate facts from assumptions.** Distinguish verified facts, binding requirements, preferences, and guesses. Record the source and scope of numbers that drive the decision. Prioritize assumptions that could change the choice.
3. **Build and compare viable options.** Start with the current approach or a proven baseline. If removing a step, role, or component, ask what required outcome could fail without it. Check a representative case before deciding whether to keep it. Compare warranted alternatives on results, cost, risk, and maintenance.
4. **Set the test before looking at outcomes.** State what to measure, the baseline, and what would make you reject or revise the option. Run the smallest useful check when authorized. If another plausible condition could reverse the result, vary the most consequential one and check again.

## Deliver the result

Lead with the recommendation or the strongest conclusion the evidence supports. When it comes from an estimate or simulation, state that and name the assumptions that could change the conclusion in the opening paragraph. Distinguish measured results from projections.

When the recommendation differs from the current approach, explain the assumption that supported that approach and the evidence that changed the judgment. If the original rationale is unknown, say so. If evidence is still missing, say what result would change the recommendation.

For a request to explain a concept, start with the phenomenon and basic conditions, then derive how it works through a small example and state where the explanation applies. Compare solutions when the user also needs to choose one. Reply in the user's language.

## Examples

- **Agent workflow.** Test a simpler workflow on the same representative tasks as the existing one. If it misses a required exception that the baseline handles, keep or redesign the step that handles it. Use the task results, elapsed time, and amount of human intervention to compare the workflows.
- **Shipping threshold.** A larger order may leave more money after shipping. Compare the total margin at equal traffic, including orders that would never be placed under the higher threshold. Test whether losing some existing larger orders would reverse the recommendation.
