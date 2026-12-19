# Excel VBA Automation Snippets

Drop these into a standard module (`Alt + F11` → `Insert` → `Module`).

---

## 1. One-Click Refresh All Queries & Pivot Tables

```vba
Option Explicit

Public Sub RefreshExecutiveReport()
    Application.ScreenUpdating = False
    Application.Calculation = xlCalculationManual

    On Error GoTo CleanUp
    ThisWorkbook.RefreshAll
    DoEvents

    Dim ws As Worksheet
    Dim pt As PivotTable
    For Each ws In ThisWorkbook.Worksheets
        For Each pt In ws.PivotTables
            pt.RefreshTable
        Next pt
    Next ws

    Application.CalculateFull
    MsgBox "All Power Query connections and Pivot Tables refreshed.", vbInformation

CleanUp:
    Application.Calculation = xlCalculationAutomatic
    Application.ScreenUpdating = True
    If Err.Number <> 0 Then
        MsgBox "Refresh error: " & Err.Description, vbExclamation
    End If
End Sub
```

---

## 2. Export Executive Summary Sheet to PDF

```vba
Option Explicit

Public Sub ExportSummaryToPDF()
    Dim ws As Worksheet
    Dim outPath As String

    Set ws = ThisWorkbook.Worksheets("Executive_Summary")
    outPath = ThisWorkbook.Path & "\Executive_Summary_" & Format(Date, "yyyymmdd") & ".pdf"

    ws.ExportAsFixedFormat _
        Type:=xlTypePDF, _
        Filename:=outPath, _
        Quality:=xlQualityStandard, _
        IncludeDocProperties:=True, _
        IgnorePrintAreas:=False, _
        OpenAfterPublish:=False

    MsgBox "Exported PDF to: " & outPath, vbInformation
End Sub
```
