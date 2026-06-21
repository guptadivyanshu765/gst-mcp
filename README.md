# GST MCP Server

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![MCP](https://img.shields.io/badge/MCP-Compatible-purple?logo=anthropic&logoColor=white)

A Model Context Protocol (MCP) server that brings GST verification capabilities directly into Claude Desktop. Instantly verify GSTINs, fetch business details, and run bulk checks — all through natural language, without switching tabs or tools.

⭐ **Star this repo if you find it useful!**

---

## Why This Exists

Anyone who has worked with GST knows the pain: you get a vendor invoice, you need to verify the GSTIN before processing it, so you open the GST portal, wait for it to load, solve a CAPTCHA, type in the GSTIN, wait again — and repeat this 50 times a day.

Finance teams waste hours on this. CAs do it manually during filing season. E-commerce platforms struggle to validate thousands of seller GSTINs at onboarding.

This MCP server eliminates that entirely. You stay in Claude, ask in plain English, and get verified results in seconds. No portal. No CAPTCHA. No tab-switching.

---

## What It Does

This server exposes 3 tools that Claude can call on your behalf:

| Tool | Description |
|------|-------------|
| `verify_gstin` | Check if a GSTIN is valid and active |
| `get_business_details` | Fetch full business info — legal name, trade name, registration date, address, business type, and more |
| `bulk_verify_gstins` | Verify a list of GSTINs in one shot and get a consolidated validity report |

### Example prompts you can use in Claude Desktop

- *"Verify this GSTIN: 27AAACR5055K1Z7"*
- *"Get business details for 29AABCT1332L1ZX"*
- *"Bulk verify these GSTINs: 27AAACR5055K1Z7, 29AABCT1332L1ZX, 07AAACR5055K1Z3"*

---

## Who Is This For

- **Chartered Accountants & Tax Consultants** — verify client GSTINs during filing season
- **Accountants & Finance Teams** — validate vendor GSTINs before processing invoices
- **Fintech Startups** — integrate GST verification into onboarding and KYB workflows
- **E-commerce Businesses** — validate seller/buyer GSTINs at scale
- **Developers** — build GST-aware AI tools on top of Claude

---

## Requirements

- Python 3.10 or higher
- Claude Desktop (latest version)
- A GST API key from [gstincheck.co.in](https://gstincheck.co.in)

---

## Getting a GST API Key

1. Go to [https://gstincheck.co.in](https://gstincheck.co.in)
2. Click **Sign Up** and create a free account
3. After logging in, go to your **Dashboard**
4. Copy your **API Key** from the API section
5. You get free credits to start — paid plans available for higher volume

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/guptadivyanshu765/gst-mcp.git
cd gst-mcp
```

### 2. Install dependencies

```bash
pip install python-dotenv requests fastmcp
```

> If you're on Python 3.11 installed via `uv`, use:
> ```bash
> python3.11 -m pip install --break-system-packages python-dotenv requests fastmcp
> ```

### 3. Create your `.env` file

```bash
cp .env.example .env
```

Open `.env` and add your API key:

```env
GST_API_KEY=your_api_key_here
```

---

## Configure Claude Desktop

Open your Claude Desktop config file:

- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

Add the following under `mcpServers`:

```json
{
  "mcpServers": {
    "gst-mcp": {
      "command": "python3.11",
      "args": ["/absolute/path/to/gst-mcp/gst_mcp.py"]
    }
  }
}
```

> **Note:** Use the absolute path to `gst_mcp.py`. If your path contains spaces, create a wrapper shell script (see [Troubleshooting](#troubleshooting)).

Restart Claude Desktop after saving.

---

## Example Usage

### Verify a single GSTIN

**You:** *Verify GSTIN 27AAACR5055K1Z7*

**Claude:**
```
GSTIN: 27AAACR5055K1Z7
Status: Active
Valid: Yes
```

---

### Get full business details

**You:** *Get business details for 27AAACR5055K1Z7*

**Claude:**
```
Legal Name:         Reliance Industries Limited
Trade Name:         Reliance Industries Limited
Status:             Active
Registration Date:  01/07/2017
Business Type:      Regular
Taxpayer Type:      Public Limited Company
Address:            5, TTC Industrial Area, Reliance Corporate Park,
                    Thane Belapur Road, Ghansoli, Navi Mumbai - 400701
Nature of Business: Manufacturing, Retail, Wholesale, Export, SEZ, and more
```

---

### Bulk verify GSTINs

**You:** *Bulk verify these: 27AAACR5055K1Z7, 29AABCT1332L1ZX, 07AAACR5055K1Z3*

**Claude:**
```
27AAACR5055K1Z7 → Valid   | Active | Reliance Industries Limited
29AABCT1332L1ZX → Valid   | Active | Tata Consultancy Services Limited
07AAACR5055K1Z3 → Invalid | GST Number not found
```

---

## Screenshots

### verify_gstin — Reliance Industries (27AAACR5055K1Z7)

> Tested live with GSTIN `27AAACR5055K1Z7` (Reliance Industries Limited, Maharashtra).
> Result returned: **Valid · Active**

![verify_gstin result](screenshots/verify_gstin.png)

---

### get_business_details — Reliance Industries

> Full business profile fetched for `27AAACR5055K1Z7`:
> Legal name, trade name, registration date (01/07/2017), address in Navi Mumbai,
> taxpayer type (Public Limited Company), and 16 business activity categories.

![get_business_details result](screenshots/get_business_details.png)

---

### MCP Inspector — Connected & Tools Listed

> GST MCP Server connected successfully in MCP Inspector v0.22.0
> with transport type STDIO. All 3 tools visible and callable.

![MCP Inspector connected](screenshots/mcp_inspector_connected.png)

> **To add screenshots:** Take screenshots of Claude Desktop or MCP Inspector
> and save them as `screenshots/verify_gstin.png`, `screenshots/get_business_details.png`,
> and `screenshots/mcp_inspector_connected.png`.

---

## Troubleshooting

### Path contains spaces

If your project path contains spaces (e.g. `MCP Server`), create a wrapper script at a path without spaces:

```bash
# Create ~/gst-mcp-server.sh
echo '#!/bin/bash
exec python3.11 "/path/with spaces/gst-mcp/gst_mcp.py"' > ~/gst-mcp-server.sh

chmod +x ~/gst-mcp-server.sh
```

Then use the wrapper in your Claude Desktop config:

```json
{
  "mcpServers": {
    "gst-mcp": {
      "command": "/Users/guptadivyanshu765/gst-mcp-server.sh"
    }
  }
}
```

### MCP Inspector timeout

Run the inspector using the wrapper script to avoid path-splitting issues:

```bash
npx @modelcontextprotocol/inspector /Users/guptadivyanshu765/gst-mcp-server.sh
```

---

## Project Structure

```
gst-mcp/
├── gst_mcp.py          # MCP server with all 3 tools
├── .env                # Your API key (never commit this)
├── .env.example        # Template for .env
├── .gitignore          # Excludes .env from git
├── screenshots/        # Add your screenshots here
└── README.md
```

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

## Acknowledgements

- [FastMCP](https://github.com/jlowin/fastmcp) — Python framework for building MCP servers
- [gstincheck.co.in](https://gstincheck.co.in) — GST verification API
- [Model Context Protocol](https://modelcontextprotocol.io) — Open protocol by Anthropic
