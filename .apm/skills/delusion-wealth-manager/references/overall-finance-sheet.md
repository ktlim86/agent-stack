# overall_finance sheet

The client's planning record lives in Google Drive at `Finance/<USER>/overall_finance`. `<USER>` is a placeholder for the client's folder name. Do not put a real client name in this repository.

The Google Drive connector and the Google Sheets connector are the tools. If either connector is not connected, say so and stop the Drive step. Do not invent a sheet, a folder, or a figure.

## Idempotent setup

1. Search Drive for folder `Finance`. Create it only if it is missing.
2. Inside `Finance`, find or create `<USER>`.
3. Inside that folder, find or create `overall_finance`.
4. Search that folder for a Google Sheet named `overall_finance`. If it exists, reuse it. Never create a second sheet with the same name.
5. If the sheet is new, create these tabs: `Financial Health`, `Wealth Protection`, `Wealth Growth`, `Goals`.
6. If a tab is missing on an existing sheet, add only the missing tab.
7. Read row 1 of each tab. Write the headers below only when row 1 is empty. If row 1 already has headers, leave them. Never overwrite existing data rows.

## Column headers

### Financial Health

One row per month and category. `Type` is `Income` or `Expense`.

`Month` | `Type` | `Category` | `Amount_SGD` | `Source` | `Notes`

`Source` is the Finance connector, a statement, or the client's own figure. A missing amount stays blank and is marked `gap` in `Notes`. Never invent a transaction.

### Wealth Protection

`Policy` | `Insurer` | `Type` | `Coverage_SGD` | `Premium_SGD` | `Payment_Source` | `Renewal_Date` | `Notes`

`Payment_Source` is `cash`, `MediSave`, or `CPF`. A missing premium or coverage stays blank and is marked `gap`.

### Wealth Growth

`Holding` | `Account` | `Target_Allocation_Pct` | `Current_Value_SGD` | `As_Of_Date` | `Notes`

`Account` includes cash, brokerage, Supplementary Retirement Scheme, and CPF Investment Scheme. A missing value stays blank.

### Goals

`Goal` | `Target_Amount_SGD` | `Target_Date` | `Priority` | `Progress` | `Notes`

`Priority` is a rank the client sets. `Progress` is the amount or percent already reached, from the sheet or the client's figure. Do not invent progress.
