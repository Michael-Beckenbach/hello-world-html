# Manual article sizes

The JSON file supplies shared defaults in cm² per unit. Format: { "version": 1, "entries": [{ "sku": "00123", "areaCm2": 25.5 }] }. Article numbers are strings, unique after trimming and case folding.

The planner reads this file over HTTP(S). Browser entries override repository defaults, then the package lookup, then the per-row fallback. Browser entries persist only in the current browser and origin and do not update GitHub. Export JSON to back up or share. To publish defaults, commit an exported JSON file to this path and reload. Local entries still take priority. Direct file opening may block the fetch; serve over HTTP(S) or import the JSON. Import merges and rejects conflicting values.

Use **add manual sizes** below the product list to save manually entered row values by article number. Entries with missing article numbers or conflicting values are skipped and reported. Open **Settings → Edit manual sizes** to review or edit saved values.
