// Tabular Editor 2/3 script: assigns a display folder to every measure.
// Use this to organize your measures automatically in Power BI.
// Power BI Desktop > External Tools > Tabular Editor > C# Script tab > paste > Run (F5) > Save (Ctrl+S)

var folders = new System.Collections.Generic.Dictionary<string, string> {
    // ===== 1 Context: Time and Comparison Selections =====
    { "Tolerance", "1 Context" },
    { "AsOf MonthEnd", "1 Context" },
    { "AsOf MonthIndex", "1 Context" },
    { "AsOf FiscalYear", "1 Context" },
    { "AsOf FiscalMonthNo", "1 Context" },
    { "Budget Exists FY", "1 Context" },
    { "Compare Selected", "1 Context" },
    
    // ===== 2 Base: Core Financial Measures =====
    { "PL Disp Month", "2 Base" },
    { "PL Signed Month", "2 Base" },
    { "PL Disp YTD", "2 Base" },
    { "PL Signed YTD", "2 Base" },
    { "Budget Disp Month", "2 Base" },
    { "Budget Signed Month", "2 Base" },
    { "Budget Disp YTD", "2 Base" },
    { "Budget Signed YTD", "2 Base" },
    
    // ===== 3 Calculated: Derived Metrics =====
    { "Gross Profit Month", "3 Calculated" },
    { "Gross Profit YTD", "3 Calculated" },
    { "Operating Expenses Month", "3 Calculated" },
    { "Operating Expenses YTD", "3 Calculated" },
    { "Net Income Month", "3 Calculated" },
    { "Net Income YTD", "3 Calculated" },
    
    // ===== 4 Variance: Budget Comparisons =====
    { "Revenue Fav Variance Month", "4 Variance" },
    { "Revenue Fav Variance YTD", "4 Variance" },
    { "Gross Profit Fav Variance Month", "4 Variance" },
    { "Gross Profit Fav Variance YTD", "4 Variance" },
    { "Operating Expenses Fav Variance Month", "4 Variance" },
    { "Operating Expenses Fav Variance YTD", "4 Variance" },
    { "Net Income Fav Variance Month", "4 Variance" },
    { "Net Income Fav Variance YTD", "4 Variance" },
    
    // ===== 5 Ratio: Financial Ratios =====
    { "Current Ratio", "5 Ratio" },
    { "Quick Ratio", "5 Ratio" },
    { "DSO Est", "5 Ratio" },
    { "Debt to Equity", "5 Ratio" },
    { "Gross Margin %", "5 Ratio" },
    { "Net Profit Margin %", "5 Ratio" },
    
    // ===== 6 Display: Text and Formatting =====
    { "Header Company", "6 Display" },
    { "Header Period", "6 Display" },
    { "Month Display", "6 Display" },
    { "Variance Status", "6 Display" },
    { "Revenue Variance Color Month", "6 Display" },
    { "Revenue Variance Color YTD", "6 Display" },
};

int done = 0;
foreach (var m in Model.AllMeasures) {
    string folder;
    if (folders.TryGetValue(m.Name, out folder)) { 
        m.DisplayFolder = folder; 
        done++; 
    }
}
Info(done + " measures assigned to display folders.");
