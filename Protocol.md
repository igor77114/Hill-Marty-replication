Research question: How reliable are the multicore design conclusions made by Hill and Marty (2008) when different assumptions and parameters are used?
Hypotheses
•	H1: My calculations will produce results that are very close to the values published by Hill and Marty (2008), allowing for small rounding differences.
•	H2: Dynamic multicore processors will perform better than asymmetric processors, while asymmetric processors will perform better than symmetric processors in all the tested situations (at the same big-core size r).
•	H3: The best size of a symmetric core will change depending on the parallel fraction (f) and the exponent (alpha).
Method
First, I will use a spreadsheet to calculate the speedup of the three multicore designs: dynamic, asymmetric, and symmetric. I will then write a separate Python script to check whether my spreadsheet calculations are correct.
After checking the results, I will change some of the parameters, especially the core-performance exponent alpha and the share of the chip budget used by non-core resources, to see how they affect processor performance. Planned ranges: alpha from 0.3 to 0.9, and non-core share from 0% to 40%.
Finally, I will compare the results to understand whether the conclusions made by Hill and Marty in 2008 remain valid under different conditions.
