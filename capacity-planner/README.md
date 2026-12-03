# Supply Center Capacity Planner

The Supply Center Capacity Planner helps you estimate the storage surface and number of appliances needed for an Express or Standard Supply Center. It combines your product list, package footprints, stock quantities and storage conditions into an allocation overview and reports.

[Open the Capacity Planner](https://michael-beckenbach.github.io/hello-world-html/capacity-planner/)

The planner is a decision-support tool. Check product-specific storage requirements, actual package dimensions, door clearances and local safety rules separately. The planner does not validate whether a product is assigned to the correct temperature.

## Get started

1. Open the planner in a browser. The start window shows the current version and publication date.
2. Select the **Supply Center Type** (Express or Standard), **Region**, **Currency** and **Calculation** mode. The region determines the available appliance profiles and displayed measurement units.
3. Choose the relevant **Proposal timeframe** or **Need for** period. Select sample data or an empty plan, or use one of the import options described below.
4. Select **Start Planning**. Enter a project name in the header and review the product list and appliance overview.
5. Use **Settings** in the header to reopen the setup window. The calculation mode, time period, currency, Supply Center type and region can also be changed from the main screen.

The planner stores your working plan in your browser. If previous planning data is found when starting with sample data, you can choose whether to continue with it or load the sample. **Empty planning** clears the saved planning state. Browser storage is tied to the browser and site; it is not a shared project backup. Use **Project Export** to save a portable copy.

## Add or import products

The **Stock List** is on the left. Add a row with **+ Add Product**, edit the fields directly, or select **Delete** on a row. **Clear** removes the product list after confirmation. Calculations update as you edit.

For each product, review:

| Field | What to enter or check |
| --- | --- |
| SKU | Article or catalog number. Enter it as text, including leading zeroes. A SKU is needed to save a manual size for that article. |
| Name | Product description. |
| Package Size | Package size used by the built-in size lookup. |
| cm² / unit or in² / unit | The footprint per unit. A red input appears when no usable package-size mapping or manual database entry is available. |
| Stock Max | Proposed stock quantity. |
| Annual demand | Annual consumption, used when calculating a demand-based quantity and for revenue estimates. |
| Unit price | Price per unit in the selected display currency. The planner does not perform currency conversion. |
| Storage condition | Select **4 °C**, **−20 °C** or **RT**. Verify the selection after importing. |
| Notes | Optional product notes. |

**Required storage qty** is calculated by the planner. Scroll the product table horizontally to reach columns that do not fit on screen.

### Import a stock list

Select **Stock List Template** to download a template, then complete it and select **Stock List Import**. Excel (`.xlsx`, `.xls`, `.xltx`), CSV and stock-list JSON are supported. For spreadsheets, the first worksheet is used. Importing replaces the current product rows, so export your project first if you need to keep them.

The spreadsheet functions depend on a browser-loaded library. If it is unavailable, the template and report can fall back to CSV; use CSV or JSON for importing. Check imported article numbers, quantities and storage conditions before relying on the result, particularly if your spreadsheet has converted identifiers or changed their leading zeroes.

### Find and organize rows

Use **Search** for a SKU, name, package size or other displayed product details. Use the **Temperature** filter to show a storage condition or products with missing/manual dimensions. **Sort** can arrange rows by import order, SKU, name, storage condition, quantity or missing area. The **Visible products** indicator reflects the current filters; planning uses the active product list rather than only the rows visible after filtering.

## Calculation and appliance planning

### Quantity and area

- **Use Stock Max / Proposal** uses the entered Stock Max as the required storage quantity. The **Proposal timeframe** describes how many weeks that quantity covers for the revenue estimate.
- **Calculate storage quantity** uses annual demand and the selected **Need for** period: `ceil(annual demand ÷ 52 × selected weeks)`. If a positive annual demand is not available, the planner falls back to the entered Stock Max.
- **Occupied surface** is the required storage quantity multiplied by the selected footprint per unit. Calculations use cm² internally. EMEA displays and accepts cm/cm²; NA displays and accepts inches/in² in the product table.

The selected currency changes how values are displayed. Stock value and weekly/annual revenue are estimates based on the entered prices, the selected mode and timeframe; they are not a currency conversion or a sales forecast. In demand mode, the planner's weekly-revenue calculation also divides by the selected need-week factor. Review **Calculation Notes** at the bottom of the screen for the calculation assumptions.

### Appliance and shelf overview

The right-hand tabs show **4 °C**, **−20 °C**, **RT** and **Bins**. The calculated-appliance icons above the list open the appliance settings for each temperature.

For 4 °C and −20 °C, the planner estimates appliances using the selected region, appliance profile and required surface. Automatic selection can combine current models; you can select a model for a temperature or change an individual appliance using its **Change** control. Changing the region resets appliance choices and overrides and selects the region's default currency.

The planner uses a maximum of **90%** of appliance and shelf/drawer surface as usable capacity. It distributes products across appliances and shelves; a product quantity can be split. Expand a shelf or drawer in the right-hand overview to see its assigned products. Check the actual physical fit and operating requirements before making a final selection.

RT products remain in the stock list. By default, the planner assumes the customer provides room-temperature storage and does not include RT refrigerators in the appliance estimate. To see a rough refrigerator-equivalent comparison, open the RT appliance settings and select **Use refrigerators for RT storage**. The **Bins** tab is a dimensional reference; bins are not included in the appliance-count formula.

### Key figures

The bottom bar shows active product lines, occupied surface, appliance count, stock value, estimated weekly and annual revenue, missing dimensions, maximum utilization and visible products. The **Missing dimensions** figure is based on whether a package-size mapping or an article database size is available; a row-level manual entry can still be counted as a missing package-size mapping. Inspect the row itself to confirm whether a manual area has been supplied.

## Manual article sizes

Manual sizes provide an article-specific footprint and take priority over the package-size lookup. A browser-saved article size takes priority over the shared repository value for the same SKU. If neither exists, the planner uses a valid package-size lookup; when that is missing, it uses the positive manual value entered in the product row.

### Enter and propose sizes

1. If a product has no usable size, enter its footprint in the red **cm² / unit** or **in² / unit** cell and make sure the SKU is present. The product-list entry follows the selected region's unit.
2. Select **+ add manual sizes** beside **Missing Dimensions**. The planner saves eligible entries in this browser and opens a prepared email proposal to Michael Beckenbach. The proposal's structured data is always expressed in **cm²**.
3. Review the email and **send it yourself**. The button prepares an email; it does not send one automatically.
4. Michael receives a Power Automate approval request. After approval, the GitHub process validates the proposal and adds new entries to the shared file. Other users can load the shared value when they open or reload the planner. Changes are not shared merely because they were saved locally.

Article numbers are compared after trimming and without regard to letter case. Identical existing values are treated as already present. Conflicting values, duplicate rows with different values and rows without a SKU are reported instead of silently overwritten. A GitHub proposal containing a conflicting existing value is rejected without changing the shared file. If the prepared email is too large, submit fewer product rows at a time.

### Review, edit and exchange sizes

Open **Settings → Edit manual sizes** to see article numbers, areas and their source. Select **Edit** beside a row, change the values, and select **Save**. You can also add a manual size in this window. These changes are saved in the current browser and do **not** by themselves update the shared GitHub file or send a proposal. A locally changed value can therefore differ from the shared value and will take priority in that browser. Repository-origin article numbers cannot be renamed locally; add a new article instead.

Use **Export JSON** to back up or share the effective list, and **Import JSON** to merge a previously exported list into the current browser. Conflicting imported values are rejected rather than overwritten silently. The shared database is read from the public GitHub repository; it requires network access and is subject to GitHub API availability and rate limits. More details for maintainers are in [the manual-sizes folder](manual-sizes/) and [the approval-flow documentation](manual-sizes/FLOW.md).

## Save, restore and share a project

- **Project Export** downloads a JSON snapshot containing the planning data and settings. Its filename includes the date, Supply Center type and project name. Use **Project Import** to restore it; importing replaces the current project state.
- **Project Excel Report** creates a workbook with an overview, article list and appliance/shelf details. If the spreadsheet library is unavailable, a CSV stock-list fallback is offered instead.
- **Project Print Report** opens a printable project overview, including article and appliance details. Use the browser's print controls to print or save it as a PDF.

Project files and browser-saved manual sizes serve different purposes. Export both the project and the manual-size JSON if you need portable backups of both. Shared database updates require the proposal and approval process above.

## Troubleshooting

- **A size is missing:** Check the package-size spelling and SKU, then enter a positive manual footprint in the highlighted cell. Confirm the selected measurement unit.
- **A product is not visible:** Clear the search and temperature filter. Check the **Visible products** count.
- **A proposed size is not shared:** Confirm that the prepared email was sent, approved and processed successfully. A Power Automate dispatch can succeed even if the subsequent GitHub workflow fails; ask the flow owner to check both runs. Reload the planner after a successful update.
- **A different size appears in your browser:** Check **Settings → Edit manual sizes**. A local browser entry overrides the shared repository entry for the same SKU.
- **The shared list is unavailable:** Check your network connection and the message in the manual-sizes window. Locally saved entries can still be used, but the latest shared values may not be available.
- **A device result seems unexpected:** Check region, temperature, calculation mode, quantities, size and appliance selection. Missing footprints are not a reliable basis for a final capacity decision.
