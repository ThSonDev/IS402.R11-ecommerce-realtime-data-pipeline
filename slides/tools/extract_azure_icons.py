"""Extract the Azure Architecture Icons used in the deck from the official zip.
Usage: python -I slides/tools/extract_azure_icons.py <Azure_Public_Service_Icons_V23.zip>
Source: https://learn.microsoft.com/azure/architecture/icons/ (zip: arch-center.azureedge.net/icons/)
"""
import os
import sys
import zipfile

OUT = os.path.join(os.path.dirname(__file__), "..", "img", "azure")
WANT = {
    "analytics/00039-icon-service-Event-Hubs.svg": "event_hubs",
    "analytics/00042-icon-service-Stream-Analytics-Jobs.svg": "stream_analytics",
    "analytics/00606-icon-service-Azure-Synapse-Analytics.svg": "synapse",
    "compute/10029-icon-service-Function-Apps.svg": "functions",
    "databases/10130-icon-service-SQL-Database.svg": "sql_database",
    "storage/10086-icon-service-Storage-Accounts.svg": "storage",
    "general/10019-icon-service-Cost-Management.svg": "cost_management",
    "general/10793-icon-service-Cost-Budgets.svg": "budget",
    "identity/10227-icon-service-Managed-Identities.svg": "managed_identity",
    "general/10007-icon-service-Resource-Groups.svg": "resource_group",
    "monitor/00001-icon-service-Monitor.svg": "monitor",
    "security/10245-icon-service-Key-Vaults.svg": "key_vault",
}
z = zipfile.ZipFile(sys.argv[1])
os.makedirs(OUT, exist_ok=True)
for member, name in WANT.items():
    with z.open("Azure_Public_Service_Icons/Icons/" + member) as src, open(os.path.join(OUT, name + ".svg"), "wb") as dst:
        dst.write(src.read())
print("ok", len(WANT))
