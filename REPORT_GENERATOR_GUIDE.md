# Report Generator Usage Guide

## Quick Start

```powershell
python generate_report.py
```

This will create: **OR_Project_Report.docx**

## What Gets Generated Automatically

✅ **Complete Report Structure** (7 major sections)
- Cover page with team table template
- Problem statement (objectives, scope, significance)
- Mathematical formulations (LP, Assignment, Transportation)
- Data and assumptions section
- Results section with 10 screenshot placeholders
- Source code section with paste instructions
- Conclusion and references

✅ **Professional Formatting**
- Times New Roman 12pt (body text)
- Proper heading hierarchy (H1, H2, H3)
- Single line spacing as per requirements
- 1-inch margins all around
- Bordered placeholder boxes for screenshots/code

✅ **Screenshot Placeholders** (10 locations marked in RED)
1. LP full results (metrics + table + chart)
2. LP bar chart (close-up visualization)
3. Sensitivity setup (parameter sliders)
4. Sensitivity line chart (results graph)
5. Assignment table (optimal matching)
6. Assignment heatmap (green matrix)
7. Transportation table (shipment plan)
8. Transportation heatmap (blue matrix)
9. Sidebar controls (parameter inputs)
10. Custom test (before/after comparison)

## Step-by-Step Completion Process

### Step 1: Generate Base Document
```powershell
python generate_report.py
```
Expected output: "✅ REPORT GENERATED SUCCESSFULLY!"

### Step 2: Fill Team Information
Open `OR_Project_Report.docx` and edit:
- Team logo (optional)
- Roll numbers (all 5 members)
- Names (all 5 members)
- Section
- Submission date (auto-filled, can adjust)

### Step 3: Capture Screenshots

**Run your app first:**
```powershell
python -m streamlit run src/streamlit_app.py
```

**Screenshot checklist:**

| # | Location | What to Capture | How to Find |
|---|----------|-----------------|-------------|
| 1 | LP Results | Full results panel (metrics + table + chart) | Go to "Linear Programming" tab → Scroll to see all |
| 2 | LP Chart | Just the bar chart (close-up) | Same tab → Focus on allocation chart |
| 3 | Sensitivity Setup | Parameter selection + sliders | Go to "Sensitivity Analysis" tab → Show parameter dropdown + range sliders |
| 4 | Sensitivity Results | Line chart + interpretation | Same tab → After clicking "Run Analysis" |
| 5 | Assignment Table | Optimal assignment list | Go to "Assignment Problem" tab → Show assignment table |
| 6 | Assignment Heatmap | Green cost matrix | Same tab → Show the green heatmap below |
| 7 | Transport Table | Shipment plan table | Go to "Transportation" tab → Show shipment details |
| 8 | Transport Heatmap | Blue distribution matrix | Same tab → Show the blue heatmap |
| 9 | Sidebar Controls | Left sidebar with inputs | Any tab → Show sidebar with parameters |
| 10 | Custom Test | Before/after of parameter change | Sensitivity tab → Show different parameter values side-by-side |

**Screenshot tips:**
- Use Windows Snipping Tool (Win+Shift+S)
- Capture at high resolution
- Include relevant labels and numbers
- Make sure charts are visible
- Use full-screen browser for cleaner captures

### Step 4: Insert Screenshots

For each red placeholder box:
1. Right-click on the placeholder text
2. Select "Insert" → "Picture" → "This Device..."
3. Choose your screenshot file
4. Resize image to fit within page margins
5. Delete the red placeholder text
6. Add caption if needed

### Step 5: Add Source Code

1. Open `src/streamlit_app.py` in VS Code
2. Select all (Ctrl+A)
3. Copy (Ctrl+C)
4. In Word, find Section 5 (Source Code)
5. Delete the green placeholder instructions
6. Paste your code
7. Select all pasted code
8. Format: **Consolas font, size 9pt, single line spacing**
9. Consider using syntax highlighting (Word has limited support)

### Step 6: Fill Result Values

Search for `[INSERT VALUE]` throughout the document and replace with actual values from your app:

**LP Results:**
- Objective value (Total Users Served): ~1,055
- Total Hours Allocated: ~190-200
- Utilization percentage: ~95-100%

**Assignment Results:**
- Total assignment cost: ~42-48
- Average cost per assignment: ~4.2-4.8
- Best/worst match costs

**Transportation Results:**
- Total transportation cost: ~3,200-3,400
- Average cost per book: ~2.8-3.0
- Main shipment routes with values

**Sensitivity Analysis:**
- Marginal value: ~5.27 users/hour
- Percentage gain from 10% increase: ~10%
- Slopes for different parameters

### Step 7: Customize Content

Optional edits:
- Expand conclusion with your insights
- Add additional analysis or observations
- Modify recommendations based on your results
- Update references if you used additional sources
- Add acknowledgments section

### Step 8: Final Review

**Checklist:**
- [ ] All 10 screenshots inserted and properly sized
- [ ] All `[INSERT VALUE]` placeholders filled
- [ ] Source code pasted with font size 9pt
- [ ] Team information complete
- [ ] No red placeholder boxes remaining
- [ ] Page breaks look good
- [ ] Formulas render correctly
- [ ] Tables aligned properly
- [ ] Grammar and spelling checked
- [ ] Page numbers added (optional: Insert → Page Number)

### Step 9: Save as PDF

1. File → Save As
2. Choose "PDF" from file type dropdown
3. Save as: `OR_Project_Report_[YourSection].pdf`
4. Verify PDF looks correct

### Step 10: Submission

Package files:
```
Submission/
├── OR_Project_Report_[YourSection].pdf    (Main report)
├── src/streamlit_app.py                    (Source code)
├── requirements.txt                         (Dependencies)
├── data/data_documentation.md               (Data reference)
└── README_FIRST.md                          (Quick start guide)
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'docx'"

Install the required package:
```powershell
pip install python-docx
```

### Screenshots look blurry

- Use higher resolution captures
- Don't resize images too much in Word
- Capture at 100% browser zoom

### Code formatting breaks

- Paste as plain text first
- Then apply Consolas 9pt formatting
- Check "Don't add space between paragraphs of same style"

### Document too long

- Reduce image sizes (right-click → Format Picture → Size)
- Ensure single line spacing throughout
- Remove extra blank lines

### Missing values from app

Run the app and navigate through all tabs to see results:
```powershell
python -m streamlit run src/streamlit_app.py
```

## Advanced Customization

### Adding Your Logo

Replace the logo placeholder:
1. Create logo image (PNG/JPG, ~300x200px recommended)
2. Save as `logo.png` in project root
3. In Word, right-click logo placeholder
4. Insert → Picture → select your logo
5. Resize to fit nicely on cover page

### Custom Section Ordering

You can rearrange sections in Word:
- Cut/paste entire sections
- Update table of contents (if added)
- Adjust numbering

### Adding Table of Contents

1. Place cursor after cover page
2. References → Table of Contents → Automatic
3. Word will generate based on headings
4. Update before final save (right-click TOC → Update Field)

## Quality Checklist

Before submission, verify:

**Content Quality:**
- [ ] All technical details accurate
- [ ] Results match your app output
- [ ] Explanations are clear
- [ ] No placeholder text remaining

**Formatting Quality:**
- [ ] Consistent fonts (Times New Roman 12pt, Consolas 9pt for code)
- [ ] Single line spacing throughout
- [ ] Professional appearance
- [ ] Screenshots clear and labeled

**Completeness:**
- [ ] All 7 sections present
- [ ] 10 screenshots inserted
- [ ] Complete source code included
- [ ] References formatted properly

## Estimated Time

- Document generation: **2 minutes**
- Team info + screenshots: **30 minutes**
- Code paste + formatting: **15 minutes**
- Value insertion + review: **30 minutes**
- Final polishing: **15 minutes**

**Total: ~90 minutes** (well-spent for a professional report!)

## Tips for Best Results

1. **Screenshot Organization**: Name files descriptively (e.g., `lp_results.png`, `assignment_heatmap.png`)
2. **High Contrast**: Ensure app themes show clear colors in screenshots
3. **Full Context**: Capture enough surrounding UI to show what section you're in
4. **Consistent Style**: Use same zoom level for all screenshots
5. **Code Formatting**: Use find/replace to ensure consistent indentation
6. **Proofread**: Read entire document once before converting to PDF
7. **Backup**: Keep a .docx copy before converting to PDF
8. **Version Control**: Save intermediate versions (v1, v2, final)

## Support

If you encounter issues:
1. Check this guide first
2. Review `PROJECT_VERIFICATION.md` for requirements
3. Consult `USER_GUIDE.md` for app usage
4. Check your app is running correctly

## Quick Command Reference

```powershell
# Generate report
python generate_report.py

# Run app to get results for screenshots
python -m streamlit run src/streamlit_app.py

# Install missing dependency
pip install python-docx

# View project structure
tree /F
```

Good luck with your report! 📄✨
