# System design

The scored-answer component links a question ID and answer ID to a rubric ID and version. The rubric defines criterion IDs and maximum points. A scorer proposal supplies points, a reason, and one observation for each criterion. Totals are derived from the criterion points.

| Consumer | Available information |
| --- | --- |
| Instructor review | The answer, rubric, original proposal, and exact answer quotations. The instructor can confirm the proposal or correct points, an observation, or both, with reasons. |
| Learner-state estimation | The effective criterion scores and observations together with the review status. A pending result reflects the proposal. A reviewed result reflects the instructor decision. |
| Question selection | The same effective result, review status, and question and rubric references. How to use those inputs to choose the next question remains a design decision. |

An observation distinguishes demonstrated understanding, an explicit contradiction, and insufficient evidence. Demonstrated understanding and explicit contradictions require a quotation. Insufficient evidence can stand without one. The component verifies that each quotation occurs verbatim in the answer. The scorer and instructor judge what it supports.

The component keeps the original proposal alongside one instructor decision. Effective scores and observations apply the recorded corrections to that proposal. How to connect the resulting assessment to later learner-state updates and question selections remains open.
