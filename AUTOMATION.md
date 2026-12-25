# Automate a federal bid review

Run the optional offline utility with Python 3.10+ and an exported BidWindow REPORT or dataset JSON array. It reads standard input, writes ranked JSON and makes no network requests. There is no API fee or account requirement for this script.

Try the fictional example from the repository root in a POSIX shell.

    python3 triage.py 2030-01-01T10:00:00Z < example.json

For a current report in PowerShell, omit the example date to use the current UTC time.

    Get-Content -Raw report.json | python triage.py | Set-Content ranked.json

Run after downloading each new report. Priority 0 flags shortened deadlines. Priority 1 contains initial, new and revised opportunities. Priority 2 flags possible extensions. Priority 3 requires manual review, including items that left the screen. Unchanged rows are skipped. The example should return EX-1, EX-3, EX-2 in that order. Verify dates and amendments on SAM.gov. Empty output alone cannot establish that no opportunities exist.

The publisher operates [BidWindow](https://apify.com/illyria/bidwindow-sam-gov-bid-tracker). Optional live reports run on Apify and cost $0.49 per first nonempty or changed industry report at publication.
