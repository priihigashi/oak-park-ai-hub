"""ads_calls_feed.py: copy Google Ads call times into the OPC Ads Data sheet.

READ-ONLY on Google Ads. Appends only new rows to the tab TAB, which the lead
tracker reads to tell whether a phone lead came from an ad. Google exposes the
area code only, never the full number. Logs print counts only.
"""
import datetime
import json
import os
import urllib.parse
import urllib.request

CUSTOMER_ID = "8945889168"
TAB = "Ligações do anúncio"
DAYS_BACK = 45
API = "https://sheets.googleapis.com/v4/spreadsheets"


def new_rows(calls, existing, today):
    """Calls inside the window that are not in the sheet yet, oldest first."""
    since = (today - datetime.timedelta(days=DAYS_BACK)).isoformat()
    seen = {(r + ["", ""])[0] + "|" + (r + ["", ""])[1] for r in existing}
    fresh = {}
    for row in calls:
        key = row[0] + "|" + row[1]
        if row[0][:10] >= since and key not in seen:
            fresh[key] = row
    return [fresh[k] for k in sorted(fresh)]


def fetch_calls():
    from google.ads.googleads.client import GoogleAdsClient

    client = GoogleAdsClient.load_from_dict({
        "developer_token": os.environ["GOOGLE_ADS_DEVELOPER_TOKEN"],
        "client_id": os.environ["GOOGLE_ADS_CLIENT_ID"],
        "client_secret": os.environ["GOOGLE_ADS_CLIENT_SECRET"],
        "refresh_token": os.environ["GOOGLE_ADS_REFRESH_TOKEN"],
        "use_proto_plus": True,
    })
    rows = client.get_service("GoogleAdsService").search(
        customer_id=CUSTOMER_ID,
        query="""
            SELECT call_view.start_call_date_time, call_view.caller_area_code,
                   call_view.call_duration_seconds, call_view.call_status, call_view.type
            FROM call_view
        """)
    out = []
    for row in rows:
        c = row.call_view
        out.append([str(c.start_call_date_time)[:19], str(c.caller_area_code or ""),
                    str(c.call_duration_seconds or ""), c.call_status.name, c.type_.name])
    return out


def sheets_token():
    td = json.loads(os.environ["SHEETS_TOKEN"])
    data = urllib.parse.urlencode({
        "client_id": td["client_id"], "client_secret": td["client_secret"],
        "refresh_token": td["refresh_token"], "grant_type": "refresh_token",
    }).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", data, timeout=30) as r:
        return json.load(r)["access_token"]


def sheets_call(token, path, body=None, method="GET"):
    req = urllib.request.Request(
        f"{API}/{os.environ['OPC_ADS_SHEET_ID']}/values/{path}",
        data=json.dumps(body).encode() if body else None, method=method,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    token = sheets_token()
    tab = urllib.parse.quote(f"'{TAB}'")
    existing = sheets_call(token, f"{tab}!A2:B").get("values", [])
    calls = fetch_calls()
    rows = new_rows(calls, existing, datetime.date.today())
    if rows:
        sheets_call(token, f"{tab}!A1:append?valueInputOption=RAW&insertDataOption=INSERT_ROWS",
                    {"values": rows}, "POST")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    sheets_call(token, f"{tab}!G1:H1?valueInputOption=RAW",
                {"values": [["Última conferência", stamp]]}, "PUT")
    print(f"calls read: {len(calls)} | already in sheet: {len(existing)} | added: {len(rows)}")


if __name__ == "__main__":
    main()
