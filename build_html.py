import os
import base64

def get_b64(path):
    with open(path, 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode('utf-8')

logo_b64 = get_b64('/Users/asjadmac/Desktop/cht/assets/logo_transparent.png')
bus_b64 = get_b64('/Users/asjadmac/Desktop/cht/assets/volvo_bus_transparent.png')

html_content = f"""<!DOCTYPE html>
<html lang="hi">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Maa Laxmi Travels - Bus Ticket Generator</title>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800;900&family=Montserrat:wght@500;600;700;800;900&display=swap" rel="stylesheet">
    
    <!-- Html2Canvas and jsPDF CDNs for PNG/PDF Download -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>

    <style>
        :root {{
            --primary-blue: #08204d;
            --header-blue: #0b2545;
            --accent-red: #c00000;
            --text-dark: #0f172a;
            --border-blue: #003366;
            --bg-light: #f1f5f9;
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: 'Montserrat', sans-serif;
            background: #e2e8f0;
            color: #1e293b;
            padding: 20px;
        }}

        .main-wrapper {{
            max-width: 1320px;
            margin: 0 auto;
            display: grid;
            grid-template-columns: 380px 1fr;
            gap: 25px;
            align-items: start;
        }}

        @media (max-width: 1024px) {{
            .main-wrapper {{
                grid-template-columns: 1fr;
            }}
        }}

        /* --- CONTROL PANEL / FORM STYLING --- */
        .editor-panel {{
            background: #ffffff;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.08);
            border: 1px solid #cbd5e1;
        }}

        .editor-panel h2 {{
            font-size: 18px;
            color: var(--primary-blue);
            margin-bottom: 15px;
            padding-bottom: 8px;
            border-bottom: 2px solid #e2e8f0;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .form-group {{
            margin-bottom: 12px;
        }}

        .form-group label {{
            display: block;
            font-size: 12px;
            font-weight: 700;
            color: #475569;
            margin-bottom: 4px;
            text-transform: uppercase;
        }}

        .form-row {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
        }}

        .input-control {{
            width: 100%;
            padding: 9px 12px;
            border: 1px solid #94a3b8;
            border-radius: 6px;
            font-size: 13px;
            font-family: inherit;
            outline: none;
            transition: all 0.2s ease;
        }}

        .input-control:focus {{
            border-color: #2563eb;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
        }}

        .action-btns {{
            display: flex;
            flex-direction: column;
            gap: 10px;
            margin-top: 20px;
        }}

        .btn {{
            padding: 12px;
            border: none;
            border-radius: 8px;
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            transition: all 0.2s ease;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}

        .btn-png {{
            background: #16a34a;
            color: white;
        }}

        .btn-png:hover {{
            background: #15803d;
        }}

        .btn-pdf {{
            background: #2563eb;
            color: white;
        }}

        .btn-pdf:hover {{
            background: #1d4ed8;
        }}

        .btn-print {{
            background: #0f172a;
            color: white;
        }}

        .btn-print:hover {{
            background: #1e293b;
        }}

        .btn-sec-row {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 8px;
            margin-top: 5px;
        }}

        .btn-sm {{
            padding: 8px;
            font-size: 12px;
            background: #f1f5f9;
            color: #334155;
            border: 1px solid #cbd5e1;
        }}

        .btn-sm:hover {{
            background: #e2e8f0;
        }}

        /* --- PREVIEW CONTAINER --- */
        .preview-wrapper {{
            background: #ffffff;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.08);
            display: flex;
            justify-content: center;
            overflow-x: auto;
        }}

        /* --- EXACT TICKET DESIGN (PIXEL PERFECT RECREATION) --- */
        .ticket-card {{
            width: 740px;
            background: #ffffff;
            border: 3.5px solid var(--border-blue);
            border-radius: 14px;
            padding: 10px 14px 10px 14px;
            position: relative;
            box-sizing: border-box;
            color: var(--text-dark);
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
        }}

        /* Top Background Wave Accents */
        .top-wave-left, .top-wave-right {{
            position: absolute;
            top: 0;
            width: 140px;
            height: 75px;
            pointer-events: none;
            z-index: 1;
        }}

        .top-wave-left {{
            left: 0;
        }}

        .top-wave-right {{
            right: 0;
            transform: scaleX(-1);
        }}

        /* Sacred Top Text */
        .sacred-header {{
            text-align: center;
            color: var(--accent-red);
            font-size: 16px;
            font-weight: 800;
            letter-spacing: 0.5px;
            margin-top: 2px;
            margin-bottom: 2px;
            position: relative;
            z-index: 2;
        }}

        /* Header Grid: Left Logo | Center Titles | Right Volvo Bus */
        .ticket-header {{
            display: grid;
            grid-template-columns: 145px 1fr 190px;
            align-items: center;
            gap: 5px;
            padding-bottom: 6px;
            border-bottom: 2px solid var(--border-blue);
            position: relative;
            z-index: 2;
        }}

        /* Left Logo Image */
        .left-logo-box {{
            display: flex;
            justify-content: center;
            align-items: center;
        }}

        .exact-logo-img {{
            width: 140px;
            height: 110px;
            object-fit: contain;
        }}

        /* Center Header Text */
        .center-header-box {{
            text-align: center;
        }}

        .brand-title {{
            font-family: 'Cinzel', Georgia, serif;
            font-size: 33px;
            font-weight: 900;
            color: var(--primary-blue);
            line-height: 1;
            letter-spacing: -0.5px;
            margin-bottom: 5px;
        }}

        .info-row {{
            font-size: 11px;
            font-weight: 700;
            color: #1e293b;
            line-height: 1.35;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 4px;
        }}

        .info-row .phone-highlight {{
            color: var(--accent-red);
            font-weight: 800;
            font-size: 13px;
        }}

        .social-row {{
            font-size: 10.5px;
            font-weight: 700;
            color: #0f172a;
            margin-top: 2px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 4px;
        }}

        /* Right Bus Image */
        .right-bus-box {{
            display: flex;
            justify-content: flex-end;
            align-items: center;
        }}

        .exact-bus-img {{
            width: 190px;
            height: 105px;
            object-fit: contain;
        }}

        /* --- DATE & TICKET NO BAR --- */
        .date-ticket-bar {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            border: 2px solid var(--border-blue);
            border-radius: 12px;
            margin: 8px 0;
            overflow: hidden;
            background: #ffffff;
        }}

        .dt-item {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 4px 15px;
        }}

        .dt-item:first-child {{
            border-right: 2px dashed var(--border-blue);
        }}

        .dt-badge {{
            background: var(--header-blue);
            color: #ffffff;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 15px;
            font-weight: 800;
            display: flex;
            align-items: center;
            gap: 6px;
            letter-spacing: 0.5px;
        }}

        .dt-val {{
            font-size: 22px;
            font-weight: 900;
            color: var(--accent-red);
            font-family: 'Montserrat', sans-serif;
            letter-spacing: 0.5px;
        }}

        /* --- RIBBON HEADERS --- */
        .ribbon-banner {{
            background: var(--header-blue);
            color: #ffffff;
            text-align: center;
            font-size: 15px;
            font-weight: 900;
            padding: 5px 0;
            margin: 8px 0 10px 0;
            position: relative;
            clip-path: polygon(15px 0%, calc(100% - 15px) 0%, 100% 50%, calc(100% - 15px) 100%, 15px 100%, 0% 50%);
            letter-spacing: 1px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }}

        .ribbon-banner.red-ribbon {{
            background: var(--accent-red);
            margin-top: 10px;
            margin-bottom: 8px;
        }}

        /* --- PASSENGER DETAILS TABLE --- */
        .passenger-table-container {{
            border: 2px solid var(--border-blue);
            border-radius: 12px;
            padding: 8px 14px;
            margin-bottom: 10px;
        }}

        .details-grid {{
            display: grid;
            grid-template-columns: 200px 20px 1fr;
            row-gap: 6px;
            align-items: center;
            font-size: 14px;
        }}

        .lbl-col {{
            font-weight: 800;
            color: #1e293b;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .lbl-icon {{
            width: 22px;
            height: 22px;
            border-radius: 50%;
            background: var(--primary-blue);
            color: white;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 11px;
            flex-shrink: 0;
        }}

        .lbl-icon.green {{ background: #15803d; }}
        .lbl-icon.red {{ background: #b91c1c; }}

        .sep-col {{
            font-weight: 800;
            color: #0f172a;
        }}

        .val-col {{
            font-weight: 800;
            color: var(--primary-blue);
            font-size: 15px;
        }}

        .val-col.red-text {{
            color: var(--accent-red);
            font-size: 16px;
        }}

        .grid-divider {{
            grid-column: 1 / -1;
            border-bottom: 1.5px dotted #94a3b8;
            margin: 4px 0;
        }}

        .seat-badge-group {{
            display: inline-flex;
            align-items: center;
            gap: 10px;
        }}

        .seat-item-pill {{
            display: inline-flex;
            align-items: center;
            gap: 4px;
        }}

        /* --- PAYMENT BOXES --- */
        .payment-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-bottom: 10px;
        }}

        .pay-box {{
            border: 2px solid #16a34a;
            border-radius: 12px;
            padding: 6px 12px;
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .pay-box.balance-box {{
            border-color: #0284c7;
        }}

        .rupee-circle {{
            width: 38px;
            height: 38px;
            border-radius: 50%;
            background: #16a34a;
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            font-weight: 900;
            flex-shrink: 0;
        }}

        .pay-box.balance-box .rupee-circle {{
            background: #0284c7;
        }}

        .pay-info {{
            display: flex;
            flex-direction: column;
        }}

        .pay-title {{
            font-size: 12px;
            font-weight: 800;
            color: #15803d;
        }}

        .pay-box.balance-box .pay-title {{
            color: #0369a1;
        }}

        .pay-amount {{
            font-size: 22px;
            font-weight: 900;
            color: var(--accent-red);
            line-height: 1.1;
        }}

        /* --- IMPORTANT INFO SECTION --- */
        .info-rules-box {{
            border: 2px solid var(--border-blue);
            border-radius: 12px;
            padding: 8px 12px;
            margin-bottom: 8px;
        }}

        .rules-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr 1.1fr 1.3fr;
            align-items: center;
            gap: 8px;
            text-align: center;
            font-size: 10.5px;
            font-weight: 800;
            color: #1e293b;
        }}

        .rule-col {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 3px;
        }}

        .rule-col:not(:last-child) {{
            border-right: 1.5px dotted #94a3b8;
            padding-right: 6px;
        }}

        .rule-icon {{
            width: 28px;
            height: 28px;
        }}

        .cancellation-box {{
            text-align: left;
            padding-left: 4px;
        }}

        .cancellation-title {{
            color: var(--accent-red);
            font-weight: 900;
            font-size: 11px;
            margin-bottom: 2px;
        }}

        .cancellation-desc {{
            font-size: 9.5px;
            font-weight: 700;
            color: #334155;
            line-height: 1.25;
        }}

        /* --- FOOTER STRIPE & LOGOS --- */
        .footer-banner {{
            background: var(--header-blue);
            border-radius: 6px;
            padding: 5px 12px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            color: white;
            font-size: 11.5px;
            font-weight: 800;
            margin-bottom: 6px;
        }}

        .booking-phone-text {{
            color: #facc15;
            font-size: 16px;
            font-weight: 900;
            margin-left: 6px;
            letter-spacing: 0.5px;
        }}

        .partner-logos-row {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .logo-redbus {{
            background: #d8232a;
            color: white;
            font-weight: 900;
            font-size: 10px;
            padding: 2px 8px;
            border-radius: 10px;
            display: inline-flex;
            align-items: center;
            gap: 3px;
        }}

        .logo-paytm {{
            color: #00baf2;
            font-weight: 900;
            font-size: 13px;
            letter-spacing: -0.5px;
        }}

        .logo-mmt {{
            font-weight: 900;
            font-size: 11px;
            color: #000;
        }}

        .logo-mmt span {{
            background: #eb2227;
            color: white;
            padding: 1px 4px;
            border-radius: 3px;
        }}

        /* --- SIGNATURE LINE --- */
        .signature-row {{
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 11px;
            font-weight: 800;
            color: var(--primary-blue);
            margin-top: 4px;
        }}

        .sig-line {{
            flex: 1;
            border-bottom: 1.5px solid #003b73;
            height: 1px;
        }}

        /* --- PRINT MEDIA STYLES --- */
        @media print {{
            body {{
                background: white;
                padding: 0;
            }}

            .editor-panel {{
                display: none !important;
            }}

            .main-wrapper {{
                display: block;
            }}

            .preview-wrapper {{
                padding: 0;
                box-shadow: none;
            }}

            .ticket-card {{
                box-shadow: none;
                margin: 0 auto;
                page-break-inside: avoid;
            }}
        }}
    </style>
</head>

<body>

    <div class="main-wrapper">
        <!-- LEFT: EDITABLE CONTROL FORM -->
        <div class="editor-panel">
            <h2>✏️ Edit Ticket Details</h2>

            <div class="form-group">
                <label>Passenger Name</label>
                <input type="text" id="inName" class="input-control" value="Raju Kumar singh" oninput="updatePreview()">
            </div>

            <div class="form-row">
                <div class="form-group">
                    <label>Date of Visit</label>
                    <input type="text" id="inDateVisit" class="input-control" value="26/06/26" oninput="updatePreview()">
                </div>
                <div class="form-group">
                    <label>Mobile Number</label>
                    <input type="text" id="inMobile" class="input-control" value="7488202225" oninput="updatePreview()">
                </div>
            </div>

            <div class="form-row">
                <div class="form-group">
                    <label>Booking Date</label>
                    <input type="text" id="inBookingDate" class="input-control" value="28/07/26" oninput="updatePreview()">
                </div>
                <div class="form-group">
                    <label>Ticket No.</label>
                    <input type="text" id="inTicketNo" class="input-control" value="157" oninput="updatePreview()">
                </div>
            </div>

            <div class="form-row">
                <div class="form-group">
                    <label>From Location</label>
                    <input type="text" id="inFrom" class="input-control" value="Gopalganj" oninput="updatePreview()">
                </div>
                <div class="form-group">
                    <label>To Location</label>
                    <input type="text" id="inTo" class="input-control" value="Delhi" oninput="updatePreview()">
                </div>
            </div>

            <div class="form-row">
                <div class="form-group">
                    <label>Seat Count</label>
                    <input type="text" id="inSeat" class="input-control" value="1 seat" oninput="updatePreview()">
                </div>
                <div class="form-group">
                    <label>Sleeper Count</label>
                    <input type="text" id="inSleeper" class="input-control" value="2 sleeper" oninput="updatePreview()">
                </div>
            </div>

            <div class="form-row">
                <div class="form-group">
                    <label>Advance Amount</label>
                    <input type="text" id="inAdvance" class="input-control" value="₹500/-" oninput="updatePreview()">
                </div>
                <div class="form-group">
                    <label>Balance Amount</label>
                    <input type="text" id="inBalance" class="input-control" value="₹3500/-" oninput="updatePreview()">
                </div>
            </div>

            <!-- ACTION BUTTONS -->
            <div class="action-btns">
                <button class="btn btn-png" onclick="downloadPNG()">
                    🖼️ Download PNG Image
                </button>
                <button class="btn btn-pdf" onclick="downloadPDF()">
                    📄 Download PDF File
                </button>
                <button class="btn btn-print" onclick="window.print()">
                    🖨️ Print Ticket
                </button>
                <div class="btn-sec-row">
                    <button class="btn btn-sm" onclick="generateRandomTicket()">
                        🎲 Random Ticket #
                    </button>
                    <button class="btn btn-sm" onclick="resetDefaults()">
                        🔄 Reset Form
                    </button>
                </div>
            </div>
        </div>

        <!-- RIGHT: LIVE BUS TICKET PREVIEW -->
        <div class="preview-wrapper">
            <div class="ticket-card" id="ticketElement">

                <!-- Decorative Corner Waves SVG -->
                <svg class="top-wave-left" viewBox="0 0 140 75" fill="none">
                    <path d="M0 0C50 25 90 12 140 0V32C90 45 50 35 0 75V0Z" fill="#38bdf8" opacity="0.25" />
                    <path d="M0 0C35 32 80 22 115 0V16C80 32 35 42 0 48V0Z" fill="#0284c7" opacity="0.4" />
                </svg>
                <svg class="top-wave-right" viewBox="0 0 140 75" fill="none">
                    <path d="M0 0C50 25 90 12 140 0V32C90 45 50 35 0 75V0Z" fill="#38bdf8" opacity="0.25" />
                    <path d="M0 0C35 32 80 22 115 0V16C80 32 35 42 0 48V0Z" fill="#0284c7" opacity="0.4" />
                </svg>

                <!-- Sacred Header -->
                <div class="sacred-header">
                    🙏 !! जय माता दी !! 🙏
                </div>

                <!-- Ticket Header Section -->
                <div class="ticket-header">
                    <!-- Left Logo Box: EXACT IMAGE FROM REFERENCE -->
                    <div class="left-logo-box">
                        <img src="{logo_b64}" alt="Bus Ticket Booking Logo" class="exact-logo-img" />
                    </div>

                    <!-- Center Brand Titles -->
                    <div class="center-header-box">
                        <h1 class="brand-title">MAA LAXMI TRAVELS</h1>
                        <div class="info-row">
                            <span>📍 Maa Laxmi Complex, Banjari Pokhara, Shiv Mandir, Gopalganj</span>
                        </div>
                        <div class="info-row" style="margin-top: 1px;">
                            <span>👤 Prop. – Raju Kumar Singh</span>
                            <span style="margin: 0 4px;">|</span>
                            <span>Mo. – <span class="phone-highlight">7488202225</span></span>
                        </div>
                        <div class="social-row">
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="#ff0000"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="#1877f2"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
                            <span>YouTube – Facebook : Maa Laxmi Travels Gopalganj</span>
                        </div>
                    </div>

                    <!-- Right Volvo Bus Image: EXACT PHOTO FROM REFERENCE -->
                    <div class="right-bus-box">
                        <img src="{bus_b64}" alt="Volvo Bus" class="exact-bus-img" />
                    </div>
                </div>

                <!-- Date & Ticket No Bar -->
                <div class="date-ticket-bar">
                    <div class="dt-item">
                        <div class="dt-badge">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
                            DATE:
                        </div>
                        <div class="dt-val" id="outBookingDate">28/07/26</div>
                    </div>
                    <div class="dt-item">
                        <div class="dt-badge">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v2z"/><path d="M13 5v14"/><path d="M9 9h.01"/><path d="M9 15h.01"/><path d="M17 9h.01"/><path d="M17 15h.01"/></svg>
                            TICKET NO.:
                        </div>
                        <div class="dt-val" id="outTicketNo">157</div>
                    </div>
                </div>

                <!-- Passenger Details Ribbon -->
                <div class="ribbon-banner">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
                    PASSENGER DETAILS
                </div>

                <!-- Passenger Details Table Container -->
                <div class="passenger-table-container">
                    <div class="details-grid">
                        <div class="lbl-col">
                            <span class="lbl-icon">👤</span>
                            Passenger Name
                        </div>
                        <div class="sep-col">:</div>
                        <div class="val-col red-text" id="outName">Raju Kumar singh</div>

                        <div class="lbl-col">
                            <span class="lbl-icon">📅</span>
                            Date of Visit
                        </div>
                        <div class="sep-col">:</div>
                        <div class="val-col" id="outDateVisit">26/06/26</div>

                        <div class="lbl-col">
                            <span class="lbl-icon">📞</span>
                            Mobile Number
                        </div>
                        <div class="sep-col">:</div>
                        <div class="val-col" id="outMobile">7488202225</div>

                        <div class="grid-divider"></div>

                        <div class="lbl-col">
                            <span class="lbl-icon green">📍</span>
                            From
                        </div>
                        <div class="sep-col">:</div>
                        <div class="val-col" id="outFrom">Gopalganj</div>

                        <div class="lbl-col">
                            <span class="lbl-icon red">📍</span>
                            To
                        </div>
                        <div class="sep-col">:</div>
                        <div class="val-col" id="outTo">Delhi</div>

                        <div class="lbl-col">
                            <span class="lbl-icon">🛋️</span>
                            Total Seat / Sleeper
                        </div>
                        <div class="sep-col">:</div>
                        <div class="val-col">
                            <div class="seat-badge-group">
                                <span class="seat-item-pill">
                                    <span id="outSeat">1 seat</span>
                                    <svg width="18" height="18" viewBox="0 0 24 24" fill="#0284c7"><path d="M7 13h10e1 1 0 0 0 1-1V5a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1v7a1 1 0 0 0 1 1zm-3 8h2v-4H4v4zm14-4v4h2v-4h-2zM4 9h2v6H4V9zm14 0h2v6h-2V9z"/></svg>
                                </span>
                                <span style="color: var(--primary-blue); font-weight: 900;">➔</span>
                                <span class="seat-item-pill">
                                    <span id="outSleeper">2 sleeper</span>
                                    <svg width="20" height="16" viewBox="0 0 24 24" fill="#92400e"><path d="M19 7h-8v8H3V5H1v15h2v-3h18v3h2v-9a4 4 0 0 0-4-4zm-11 6a3 3 0 1 0-3-3 3 3 0 0 0 3 3z"/></svg>
                                </span>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Payment Boxes Grid -->
                <div class="payment-grid">
                    <div class="pay-box">
                        <div class="rupee-circle">₹</div>
                        <div class="pay-info">
                            <div class="pay-title">Advance Amount</div>
                            <div class="pay-amount" id="outAdvance">₹500/-</div>
                        </div>
                    </div>
                    <div class="pay-box balance-box">
                        <div class="rupee-circle">₹</div>
                        <div class="pay-info">
                            <div class="pay-title">Balance Amount</div>
                            <div class="pay-amount" id="outBalance">₹3500/-</div>
                        </div>
                    </div>
                </div>

                <!-- Important Information Banner -->
                <div class="ribbon-banner red-ribbon">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
                    IMPORTANT INFORMATION
                </div>

                <!-- Rules & Cancellation Grid Container -->
                <div class="info-rules-box">
                    <div class="rules-grid">
                        <div class="rule-col">
                            <svg class="rule-icon" viewBox="0 0 24 24" fill="#0b2545"><path d="M17 6h-2V3c0-.55-.45-1-1-1h-4c-.55 0-1 .45-1 1v3H7c-1.1 0-2 .9-2 2v11c0 1.1.9 2 2 2h10c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2zm-6-3h2v3h-2V3z"/></svg>
                            Luggage Charges Extra
                        </div>
                        <div class="rule-col">
                            <svg class="rule-icon" viewBox="0 0 24 24" fill="#0b2545"><path d="M12 2a5 5 0 0 0-5 5c0 2.22 1.45 4.1 3.47 4.75C7.2 12.8 5 15.65 5 19h14c0-3.35-2.2-6.2-5.47-7.25C15.55 11.1 17 9.22 17 7a5 5 0 0 0-5-5zm-7 18h14v1H5v-1z"/></svg>
                            Beware of Brokers
                        </div>
                        <div class="rule-col">
                            <svg class="rule-icon" viewBox="0 0 24 24" fill="#0b2545"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-1 6h2v6h-2V7zm0 8h2v2h-2v-2z"/></svg>
                            Neither Refundable Nor Transferable
                        </div>
                        <div class="cancellation-box">
                            <div class="cancellation-title">Cancellation Policy:</div>
                            <div class="cancellation-desc">
                                Cancel any ticket 24 hours in advance, otherwise the ticket will not be cancelled.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Footer Phone Stripe & Logos -->
                <div class="footer-banner">
                    <div>
                        BOOKING NUMBER / PAY I PHONE NO.
                        <span class="booking-phone-text">📞 7488202225</span>
                    </div>

                    <div class="partner-logos-row">
                        <div class="logo-redbus">
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="white"><rect x="3" y="6" width="18" height="12" rx="3"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></svg>
                            redBus
                        </div>
                        <div class="logo-paytm">Paytm</div>
                        <div class="logo-mmt">
                            make<span>my</span>trip
                        </div>
                    </div>
                </div>

                <!-- Signature Line -->
                <div class="signature-row">
                    <span>🖊️ Signature / Recipient:</span>
                    <div class="sig-line"></div>
                </div>

            </div>
        </div>
    </div>

    <!-- JAVASCRIPT FOR REAL-TIME UPDATE & HIGH-RES PNG/PDF EXPORT -->
    <script>
        function updatePreview() {{
            document.getElementById('outName').innerText = document.getElementById('inName').value || '—';
            document.getElementById('outDateVisit').innerText = document.getElementById('inDateVisit').value || '—';
            document.getElementById('outMobile').innerText = document.getElementById('inMobile').value || '—';
            document.getElementById('outBookingDate').innerText = document.getElementById('inBookingDate').value || '—';
            document.getElementById('outTicketNo').innerText = document.getElementById('inTicketNo').value || '—';
            document.getElementById('outFrom').innerText = document.getElementById('inFrom').value || '—';
            document.getElementById('outTo').innerText = document.getElementById('inTo').value || '—';
            document.getElementById('outSeat').innerText = document.getElementById('inSeat').value || '—';
            document.getElementById('outSleeper').innerText = document.getElementById('inSleeper').value || '—';
            document.getElementById('outAdvance').innerText = document.getElementById('inAdvance').value || '₹0/-';
            document.getElementById('outBalance').innerText = document.getElementById('inBalance').value || '₹0/-';
        }}

        function generateRandomTicket() {{
            const randomNo = Math.floor(100 + Math.random() * 900);
            document.getElementById('inTicketNo').value = randomNo;
            updatePreview();
        }}

        function resetDefaults() {{
            document.getElementById('inName').value = "Raju Kumar singh";
            document.getElementById('inDateVisit').value = "26/06/26";
            document.getElementById('inMobile').value = "7488202225";
            document.getElementById('inBookingDate').value = "28/07/26";
            document.getElementById('inTicketNo').value = "157";
            document.getElementById('inFrom').value = "Gopalganj";
            document.getElementById('inTo').value = "Delhi";
            document.getElementById('inSeat').value = "1 seat";
            document.getElementById('inSleeper').value = "2 sleeper";
            document.getElementById('inAdvance').value = "₹500/-";
            document.getElementById('inBalance').value = "₹3500/-";
            updatePreview();
        }}

        /* --- DOWNLOAD PNG IMAGE --- */
        async function downloadPNG() {{
            const ticket = document.getElementById('ticketElement');
            
            try {{
                const canvas = await html2canvas(ticket, {{
                    scale: 3, // High DPI Resolution (3x)
                    useCORS: true,
                    backgroundColor: "#ffffff",
                    logging: false
                }});

                const link = document.createElement('a');
                const ticketNo = document.getElementById('inTicketNo').value || 'Ticket';
                link.download = `Maa_Laxmi_Travels_Ticket_${{ticketNo}}.png`;
                link.href = canvas.toDataURL('image/png', 1.0);
                link.click();
            }} catch (err) {{
                alert("PNG generation failed. Please try printing or screenshotting instead.");
                console.error(err);
            }}
        }}

        /* --- DOWNLOAD PDF FILE --- */
        async function downloadPDF() {{
            const ticket = document.getElementById('ticketElement');

            try {{
                const canvas = await html2canvas(ticket, {{
                    scale: 3,
                    useCORS: true,
                    backgroundColor: "#ffffff",
                    logging: false
                }});

                const imgData = canvas.toDataURL('image/png');
                const {{ jsPDF }} = window.jspdf;
                
                // Create PDF in Portrait orientation
                const pdf = new jsPDF({{
                    orientation: 'portrait',
                    unit: 'mm',
                    format: 'a4'
                }});

                const pdfWidth = pdf.internal.pageSize.getWidth();
                const margin = 10;
                const printWidth = pdfWidth - (margin * 2);
                const printHeight = (canvas.height * printWidth) / canvas.width;

                pdf.addImage(imgData, 'PNG', margin, margin + 10, printWidth, printHeight);
                const ticketNo = document.getElementById('inTicketNo').value || 'Ticket';
                pdf.save(`Maa_Laxmi_Travels_Ticket_${{ticketNo}}.pdf`);
            }} catch (err) {{
                alert("PDF generation failed. Please try the Print Ticket option instead.");
                console.error(err);
            }}
        }}
    </script>
</body>

</html>
"""

with open('/Users/asjadmac/Desktop/cht/gemini-code-1786060249723.html', 'w') as f:
    f.write(html_content)

print('Successfully generated HTML with embedded exact raster logo & Volvo bus photo!')
