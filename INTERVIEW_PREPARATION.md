# Interview preparation

Explain the design choice, show a failure case and name the limit of the evidence.

| Question | Evidence to discuss |
|---|---|
| How do you handle multiple asserted requests? | Show which input wins and how valid distinguishes zero from request 0. |
| Does carry out imply signed overflow? | Contrast 15 + 1 with 7 + 1 in four bits. Interpret both signed sums. |
| What happens between clock edges? | Change data while a latch is open. Compare its output with an edge-triggered register. |
| Why test internal carries? | A correct final sum can hide a miswired exported carry vector. |
| Can 10101 produce two matches? | Explain suffix retention and the Mealy versus Moore observation point. |

For future work, bring an actual artifact such as a timing report, BER plot or interrupt trace. Separate model assumptions, simulation evidence and lab measurements.
