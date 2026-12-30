#!/usr/bin/env python3
"""Generate the 5 search-intent landing pages for lossic.app."""
import html as html_mod
import json
import os
import re

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_STORE_IOS = "https://apps.apple.com/us/app/lossic-hi-res-music-player/id6797797967"
APP_STORE_MAC = "https://apps.apple.com/us/app/lossic-pro/id6815342921"

ALL_GUIDES = [
    ("/mac-cd-ripper/", "Mac CD Ripper"),
    ("/flac-cd-ripper/", "Rip CD to FLAC & ALAC"),
    ("/cd-to-google-drive/", "CD to Google Drive"),
    ("/lossic-vs-xld/", "Lossic vs XLD"),
    ("/lossless-music-library/", "Lossless Music Library Guide"),
]

PAGES = [
    {
        "slug": "mac-cd-ripper",
        "title": "Lossic — Mac CD Ripper in the App Store (FLAC & ALAC)",
        "desc": "Looking for a Mac CD ripper on the App Store? Lossic rips CDs to FLAC or ALAC on Mac, fetches metadata and covers from MusicBrainz, iTunes, and Discogs, uploads to your Google Drive, and plays on Mac, iPhone, and iPad.",
        "eyebrow": "Mac App Store CD Ripper",
        "h1": "A Mac CD Ripper Built for Your Whole Listening Pipeline",
        "answer": "Lossic is a CD ripper and lossless player available on the Mac App Store. Insert a CD on Mac to rip it losslessly to FLAC or ALAC, pull metadata and album art from MusicBrainz, iTunes, and Discogs, upload straight to your own Google Drive, and play instantly on Mac, iPhone, and iPad — with no Lossic server in between.",
        "sections": [
            ("How Lossic handles CD ripping on Mac", """<p>Lossic Pro removes the usual multi-app juggle between ripping, tagging, syncing, and mobile playback:</p>
<ul>
  <li><strong>Automatic album lookup:</strong> Insert a disc and Lossic queries MusicBrainz, iTunes, and Discogs for track titles, artist, album, year, and cover art.</li>
  <li><strong>Discogs fallback for obscure pressings:</strong> When automatic lookup cannot confirm an exact match, paste a Discogs release URL or numeric release ID in the rip window.</li>
  <li><strong>Lossless output:</strong> Rip directly to FLAC or ALAC without lossy compression.</li>
  <li><strong>Editable metadata &amp; artwork:</strong> Review or adjust tags and covers before files land in your library.</li>
  <li><strong>Direct Google Drive upload:</strong> Ripped albums upload from your Mac straight to your own Google Drive under Google's minimal <code>drive.file</code> scope.</li>
  <li><strong>Cross-device playback:</strong> Open Lossic on iPhone, iPad, or Mac and your new album appears ready to stream in about 0.2 seconds once queued.</li>
</ul>"""),
            ("Requirements &amp; honest App Store limitations", """<p>Because Lossic is distributed through the Mac App Store, it runs inside Apple's App Sandbox. That brings simple install, automatic updates, and strict privacy — and one clear technical boundary:</p>
<ul>
  <li><strong>No AccurateRip verification:</strong> AccurateRip requires low-level optical drive access (raw audio sectors, C2 error flags, subchannel data, full TOC, and read-offset correction) that Apple's App Sandbox does not allow any App Store app. Every Mac ripper with AccurateRip — such as XLD, dBpoweramp, fre:ac, and Silverside — is distributed outside the Mac App Store.</li>
  <li><strong>No native DSD playback:</strong> iOS has no DSD decoder. Convert DSD once to 24-bit ALAC or FLAC before importing if you have SACD-derived files.</li>
  <li><strong>Hardware needed:</strong> Any Mac with macOS and a USB/external optical drive (or built-in drive on older Macs).</li>
</ul>"""),
            ("Formats, platforms &amp; pricing", """<div class="spec-table-wrap"><table class="spec-table">
  <tr><th>CD Ripping</th><td>Mac (Lossic Pro on Mac App Store)</td></tr>
  <tr><th>Playback</th><td>Mac, iPhone, iPad (one subscription unlocks all)</td></tr>
  <tr><th>Output Formats</th><td>FLAC, ALAC (also plays AAC &amp; MP3)</td></tr>
  <tr><th>Storage</th><td>Your own Google Drive (<code>drive.file</code> scope, no Lossic backend)</td></tr>
  <tr><th>Pricing</th><td>Free download · 30-day full-feature trial · US$2.99/mo or US$29.99/yr</td></tr>
</table></div>"""),
        ],
        "faqs": [
            ("Is Lossic the best Mac CD ripper?", "It depends on what you value. If you want a Mac App Store app that rips CDs to FLAC/ALAC, fetches tags and covers, uploads straight to your Google Drive, and plays on Mac, iPhone, and iPad in one workflow, Lossic is built for that. If you require AccurateRip verification logs, choose a non-App-Store tool like XLD or dBpoweramp."),
            ("Does Lossic support AccurateRip verification?", "No. AccurateRip requires low-level drive access that Apple's App Sandbox doesn't allow any App Store app — things like raw audio sectors, C2 error flags, subchannel data, the full TOC, and read-offset correction."),
            ("Do I need a separate app to play ripped CDs on iPhone?", "No. Ripped albums upload straight to your own Google Drive and appear automatically in Lossic on iPhone, iPad, and Mac under the same subscription."),
        ],
    },
    {
        "slug": "flac-cd-ripper",
        "title": "Rip CD to FLAC (or ALAC) on Mac — Lossic",
        "desc": "How to rip audio CDs to lossless FLAC or ALAC on Mac, add cover art and tags automatically, and play them on iPhone, iPad, and Mac via your own Google Drive.",
        "eyebrow": "FLAC & ALAC Ripping Guide",
        "h1": "How to Rip a CD to FLAC on Mac (and ALAC Too)",
        "answer": "To rip a CD to FLAC on Mac without juggling separate tagging and cloud-sync tools, insert your disc into Lossic Pro, confirm the automatically fetched metadata and cover art, select FLAC (or ALAC), and rip. Lossic uploads the finished lossless tracks directly to your own Google Drive so they play on Mac, iPhone, and iPad.",
        "sections": [
            ("Step-by-step: Rip a CD to FLAC on Mac", """<ol>
  <li><strong>Connect your optical drive and open Lossic Pro on Mac.</strong> Sign in to your Google Drive once — Lossic only requests <code>drive.file</code> access to the files it creates or imports.</li>
  <li><strong>Insert the audio CD.</strong> Lossic checks MusicBrainz, iTunes, and Discogs to populate track titles, artist, album, and cover art automatically.</li>
  <li><strong>Verify tags and cover.</strong> Edit any field you want, or paste a Discogs release URL / ID if you have a rare or regional pressing.</li>
  <li><strong>Choose FLAC as your output format.</strong> Start the rip to produce lossless files with embedded metadata and artwork.</li>
  <li><strong>Play anywhere.</strong> Once uploaded to your own Drive, the album appears on your cover wall on Mac, iPhone, and iPad.</li>
</ol>"""),
            ("ALAC (Apple Lossless): Should you pick FLAC or ALAC?", """<p>Both FLAC and ALAC are mathematically lossless — neither discards any audio data from the CD, and both produce identical sound when decoded. Lossic treats both as first-class formats for ripping and playback.</p>
<ul>
  <li><strong>Pick FLAC</strong> if you want the widest cross-platform compatibility across non-Apple players, archival tools, and desktop software.</li>
  <li><strong>Pick ALAC (Apple Lossless)</strong> if you also keep files inside Apple Music, Finder, or other native Apple workflows that expect <code>.m4a</code> containers.</li>
  <li><strong>Playback speed &amp; bit-honesty:</strong> Lossic streams the original FLAC or ALAC bytes from Google Drive via HTTP range requests without re-encoding or transcoding.</li>
</ul>"""),
            ("About AccurateRip on the Mac App Store", """<p>Lossic rips losslessly inside Apple's App Sandbox. It does not perform AccurateRip verification because AccurateRip requires low-level optical drive access (raw audio sectors, C2 error flags, subchannel data, full TOC, and read-offset correction) that Apple blocks for all Mac App Store apps. If you need AccurateRip logs, see our honest <a href="/lossic-vs-xld/">Lossic vs XLD comparison</a>.</p>"""),
        ],
        "faqs": [
            ("Is FLAC better quality than ALAC?", "No. Both are bit-for-bit lossless codecs. Decoded PCM audio from a CD ripped to FLAC is identical to ALAC."),
            ("Can iPhone play FLAC files ripped on Mac?", "Yes, with Lossic. Lossic streams original FLAC and ALAC bytes directly from your own Google Drive on iPhone, iPad, and Mac without transcoding."),
            ("Does Lossic also support Hi-Res FLAC/ALAC files I already own?", "Yes. Import existing FLAC, ALAC, AAC, or MP3 files (including 24/96 and 24/192 Hi-Res PCM) via the Import picker from Google Drive, iCloud Drive, or Files."),
        ],
    },
    {
        "slug": "cd-to-google-drive",
        "title": "CD to Google Drive Pipeline — Rip, Store & Stream Lossless | Lossic",
        "desc": "Turn physical CDs into a private lossless music library stored in your own Google Drive and playable on Mac, iPhone, and iPad — with no third-party server.",
        "eyebrow": "Zero-Server Pipeline",
        "h1": "CD to Google Drive: One Unbroken Pipeline from Disc to Pocket",
        "answer": "Most lossless workflows break into four disconnected chores: ripping on a desktop, fixing tags manually, uploading folders to the cloud, and finding a phone player that streams them cleanly. Lossic connects every step into one direct pipeline: CD → FLAC/ALAC → your own Google Drive → instant playback on Mac, iPhone, and iPad.",
        "sections": [
            ("How the pipeline works", """<ol>
  <li><strong>Insert CD on Mac:</strong> Lossic Pro reads the disc and fetches metadata and cover art from MusicBrainz, iTunes, and Discogs.</li>
  <li><strong>Rip losslessly:</strong> Audio encodes straight to FLAC or ALAC with no lossy step.</li>
  <li><strong>Upload directly to your Drive:</strong> Files travel one hop from your Mac to your own Google Drive. There is no Lossic server, no Lossic account, and no copy stored on our infrastructure.</li>
  <li><strong>Stream immediately on Apple devices:</strong> Lossic uses HTTP range requests against Google Drive for fast start (~0.2s on queued album tracks), smart local caching for offline listening, and zero transcoding.</li>
</ol>"""),
            ("Why drive.file scope matters for privacy", """<p>Lossic uses Google's most restricted Drive permission: <code>drive.file</code>. That means Google itself enforces at the API level that Lossic can only see files that Lossic created or imported. Your documents, photos, and other folders remain completely invisible to the app.</p>
<p><em>Practical note:</em> Because visibility follows which app created a file, FLAC/ALAC files you already placed in Drive via a web browser should be brought in using Lossic's built-in Import feature rather than dragged into the Lossic folder manually.</p>"""),
            ("Built for offline resilience", """<p>Tracks you play stay cached on your device so commuting through tunnels or flying without Wi-Fi keeps working seamlessly. You own both the storage (Google Drive you already pay for) and the original lossless files.</p>"""),
        ],
        "faqs": [
            ("Does my music pass through Lossic servers?", "No. Lossic has no backend server. Your devices talk directly to Google Drive over a connection you can revoke at any time."),
            ("Can I import existing lossless files already in Google Drive?", "Yes. Use the Import feature in Lossic so the files gain drive.file visibility and appear immediately on your cover wall."),
            ("Why Google Drive instead of iCloud Drive?", "iCloud offers third-party apps no partial-read HTTP streaming interface, which forces whole-file downloads before playback. Google Drive's HTTP range-request API enables ~0.2s start times and smart caching. iCloud Drive is supported as an import source today."),
        ],
    },
    {
        "slug": "lossic-vs-xld",
        "title": "Lossic vs XLD: Honest Comparison for Mac CD Ripping",
        "desc": "An honest side-by-side comparison of Lossic and XLD on Mac: AccurateRip, price, metadata lookup, Google Drive sync, and mobile playback.",
        "eyebrow": "Honest Comparison",
        "h1": "Lossic vs XLD: Which Mac CD Ripper Fits You?",
        "answer": "XLD and Lossic solve slightly different problems. XLD is the classic free, non-App-Store Mac ripper with AccurateRip verification and detailed rip logs. Lossic is a Mac App Store app built around an all-in-one CD-to-phone workflow: automatic metadata and cover art, lossless FLAC/ALAC ripping, direct upload to your own Google Drive, and a built-in player for Mac, iPhone, and iPad.",
        "sections": [
            ("Side-by-side overview", """<div class="spec-table-wrap"><table class="spec-table">
  <tr><th>Aspect</th><th>Lossic</th><th>XLD</th></tr>
  <tr><td><strong>Distribution</strong></td><td>Mac App Store &amp; iOS/iPadOS App Store (sandboxed)</td><td>Outside the Mac App Store (direct download)</td></tr>
  <tr><td><strong>Price</strong></td><td>Free download, 30-day trial, US$2.99/mo or US$29.99/yr</td><td>Free</td></tr>
  <tr><td><strong>Lossless Formats</strong></td><td>FLAC, ALAC (plays AAC &amp; MP3 too)</td><td>FLAC, ALAC, WAV, AIFF, and more</td></tr>
  <tr><td><strong>AccurateRip &amp; Logs</strong></td><td>No (blocked by Apple App Sandbox)</td><td>Yes — AccurateRip, read-offset correction, detailed rip logs</td></tr>
  <tr><td><strong>Metadata &amp; Covers</strong></td><td>Automatic MusicBrainz, iTunes &amp; Discogs lookup + Discogs URL/ID paste</td><td>CDDB / MusicBrainz lookup; manual artwork &amp; tagging workflows</td></tr>
  <tr><td><strong>Cloud Sync</strong></td><td>Built-in direct upload to your own Google Drive (<code>drive.file</code>)</td><td>None built-in (manage folders yourself)</td></tr>
  <tr><td><strong>Mobile Player</strong></td><td>Built-in iPhone, iPad &amp; Mac lossless streaming player (~0.2s start)</td><td>Desktop ripper/converter only (use a separate player)</td></tr>
</table></div>"""),
            ("Where XLD shines", """<p>XLD has earned its reputation among archival collectors over many years. If you want bit-verified AccurateRip checksums, read-offset calibration, detailed <code>.log</code> files for archival collections, and a completely free desktop utility, XLD is the right tool — and it lives outside the App Store specifically because Apple's App Sandbox blocks the low-level optical drive access those features require.</p>"""),
            ("Where Lossic fits", """<p>Lossic is designed for listeners who want to rip a CD on Mac and hear it on their iPhone minutes later without managing folders, syncing apps, or separate players. One App Store subscription covers ripping on Mac, direct zero-server Google Drive storage, and instant lossless playback on Mac, iPhone, and iPad.</p>"""),
            ("Who should choose which?", """<ul>
  <li><strong>Choose XLD</strong> if you want free, archival-grade AccurateRip verification logs and already have your own cloud sync and mobile playback stack.</li>
  <li><strong>Choose Lossic</strong> if you want an App Store disc-to-pocket workflow with automatic MusicBrainz/iTunes/Discogs metadata, direct Google Drive storage, and built-in Mac/iPhone/iPad playback.</li>
  <li><strong>Use both:</strong> Many collectors rip sensitive or archival discs with XLD, then import the resulting FLAC/ALAC albums into Lossic for fast Google Drive streaming on iPhone and iPad.</li>
</ul>"""),
        ],
        "faqs": [
            ("Can I import FLAC or ALAC files ripped by XLD into Lossic?", "Yes. Use Lossic's Import feature on iPhone or Mac to bring in existing FLAC or ALAC albums from Google Drive, iCloud Drive, or Files."),
            ("Why doesn't Lossic add AccurateRip?", "Because Apple's App Sandbox prohibits raw optical drive access (C2 error flags, subchannel data, full TOC, and read-offset correction) for every app distributed through the Mac App Store."),
            ("Is Lossic replacing XLD for archival ripping?", "No. XLD remains the stronger choice when AccurateRip verification logs are mandatory. Lossic focuses on an effortless, private disc-to-pocket listening pipeline."),
        ],
    },
    {
        "slug": "lossless-music-library",
        "title": "How to Build a Lossless Music Library (Mac, iPhone & Google Drive) | Lossic",
        "desc": "A practical step-by-step guide to building and owning a lossless FLAC/ALAC music library across Mac, iPhone, iPad, and Google Drive.",
        "eyebrow": "Step-by-Step Guide",
        "h1": "How to Build a Lossless Music Library You Actually Own",
        "answer": "Building a private lossless music library takes four decisions: pick a lossless format (FLAC or ALAC), digitize your CDs and imports cleanly with accurate tags, store the files somewhere you control (like your own Google Drive), and use a player that streams original bytes without transcoding. Lossic connects ripping, Drive storage, and Apple-device playback in one workflow.",
        "sections": [
            ("1. Choose your lossless format: FLAC or ALAC", """<p>Both FLAC and ALAC preserve 100% of CD audio data (16-bit / 44.1 kHz) and support high-resolution PCM (24-bit / 96 kHz or 192 kHz). Choose <strong>FLAC</strong> for broad cross-platform compatibility, or <strong>ALAC</strong> if you want native Apple container compatibility. Avoid re-encoding from lossy sources like MP3 — always rip from CD or download lossless originals.</p>"""),
            ("2. Collect clean metadata and artwork from day one", """<p>A well-tagged library makes browsing by album, artist, composer, and disc number effortless. When ripping CDs with Lossic Pro, metadata and covers are pulled from MusicBrainz, iTunes, and Discogs automatically, and you can paste a Discogs release URL or ID for obscure pressings so wrong covers never get burned into every track.</p>"""),
            ("3. Keep your master library in storage you control", """<p>Rather than locking your files inside a proprietary cloud locker, keep them in your own Google Drive. With Lossic, your device communicates directly with Google Drive under the minimal <code>drive.file</code> scope — no Lossic account, no middleman server, and no copy of your library held by a third party.</p>"""),
            ("4. Stream original bytes — never silently transcode", """<p>What is the point of storing lossless FLAC/ALAC if your mobile player quietly converts it to AAC? Lossic streams original bytes via HTTP range requests, keeps played tracks cached for offline listening, and displays the true format badge in the player.</p>"""),
            ("5. Where Lossic fits in your workflow", """<p>If you already have FLAC/ALAC albums from Bandcamp, Qobuz, or desktop rippers like XLD, import them directly into Lossic. When you buy a new CD, pop it into your Mac with Lossic Pro to rip, tag, upload to Google Drive, and start listening on iPhone or iPad minutes later.</p>"""),
        ],
        "faqs": [
            ("How much storage does a lossless CD library need?", "A typical 1-hour audio CD ripped to FLAC or ALAC uses roughly 300–450 MB, so 100 CDs fit comfortably in about 35–45 GB of Google Drive storage."),
            ("Should I keep DSD files or convert them?", "iOS has no native DSD decoder. For reliable mobile playback without silent on-the-fly conversion, convert DSD once to 24-bit ALAC or FLAC before importing."),
            ("Can I try Lossic before paying?", "Yes. Every new install includes a 30-day full-feature trial with no card required. After that it is US$2.99/month or US$29.99/year for Mac, iPhone, and iPad."),
        ],
    },
]


def strip_html(text):
    clean = re.sub(r"<[^>]+>", "", text)
    return html_mod.unescape(re.sub(r"\s+", " ", clean)).strip()


def build_json_ld(p):
    url = f"https://lossic.app/{p['slug']}/"
    graph = [
        {
            "@type": "Organization",
            "name": "Lossic",
            "url": "https://lossic.app/",
            "logo": "https://lossic.app/icon.png",
            "email": "tautiu.dev+lossic@gmail.com",
        },
        {
            "@type": "SoftwareApplication",
            "name": "Lossic",
            "url": url,
            "applicationCategory": "MultimediaApplication",
            "operatingSystem": "macOS, iOS, iPadOS",
            "description": p["desc"],
            "offers": [
                {"@type": "Offer", "name": "30-day free trial", "price": "0", "priceCurrency": "USD"},
                {"@type": "Offer", "name": "Monthly subscription", "price": "2.99", "priceCurrency": "USD", "billingIncrement": 1, "unitText": "MONTH"},
                {"@type": "Offer", "name": "Yearly subscription", "price": "29.99", "priceCurrency": "USD", "billingIncrement": 1, "unitText": "YEAR"},
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Lossic", "item": "https://lossic.app/"},
                {"@type": "ListItem", "position": 2, "name": p["eyebrow"], "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": strip_html(q),
                    "acceptedAnswer": {"@type": "Answer", "text": strip_html(a)},
                }
                for q, a in p["faqs"]
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def render(p):
    url = f"https://lossic.app/{p['slug']}/"
    sections_html = "\n".join(
        f'    <section class="content-block">\n      <h2>{heading}</h2>\n      {body}\n    </section>'
        for heading, body in p["sections"]
    )
    faqs_html = "\n".join(
        f'      <details>\n        <summary>{q}</summary>\n        <p>{a}</p>\n      </details>'
        for q, a in p["faqs"]
    )
    related_html = "\n".join(
        f'      <a href="{href}">{label}</a>'
        for href, label in ALL_GUIDES
        if href != f"/{p['slug']}/"
    )
    ld = build_json_ld(p)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{p["title"]}</title>
  <meta name="description" content="{p["desc"]}">
  <meta property="og:title" content="{p["title"]}">
  <meta property="og:description" content="{p["desc"]}">
  <meta property="og:image" content="https://lossic.app/og.png">
  <meta property="og:url" content="{url}">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/png" href="/icon.png">
  <link rel="shortcut icon" href="/favicon.ico">
  <script type="application/ld+json">
{ld}
  </script>
  <style>
    :root {{
      --sage: #A8B394;
      --sage-deep: #4A5340;
      --sage-tint: #E7EADD;
      --ink: #333B2B;
      --muted: #757D66;
      --bg: #F6F5EE;
      --card: #FDFDF9;
      --border: #DEE2D4;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ -webkit-font-smoothing: antialiased; }}
    body {{
      background: var(--bg); color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", system-ui, sans-serif;
      line-height: 1.65;
    }}
    nav {{
      max-width: 1080px; margin: 0 auto; padding: 1.25rem 1.5rem;
      display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 0.8rem;
    }}
    .brand {{
      display: flex; align-items: center; gap: 0.6rem;
      font-weight: 700; font-size: 1.05rem; letter-spacing: -0.01em;
      color: var(--ink); text-decoration: none;
    }}
    .brand img {{ width: 28px; height: 28px; border-radius: 7px; }}
    nav .links {{ display: flex; gap: 1.2rem; align-items: center; flex-wrap: wrap; }}
    nav .links a {{ color: var(--muted); text-decoration: none; font-size: 0.92rem; font-weight: 500; }}
    nav .links a:hover {{ color: var(--ink); }}
    main {{ max-width: 800px; margin: 0 auto; padding: 2.2rem 1.5rem 3.5rem; }}
    .eyebrow {{
      display: inline-block; background: var(--sage-tint); color: var(--sage-deep);
      border: 1px solid var(--border); border-radius: 999px;
      font-size: 0.78rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase;
      padding: 0.25rem 0.75rem; margin-bottom: 1rem;
    }}
    h1 {{
      font-family: Georgia, "New York", serif;
      font-size: clamp(1.9rem, 4vw, 2.65rem); line-height: 1.18; letter-spacing: -0.02em;
      margin-bottom: 1rem;
    }}
    .answer {{
      background: var(--card); border: 1px solid var(--border); border-left: 4px solid var(--sage-deep);
      border-radius: 12px; padding: 1.15rem 1.35rem; font-size: 1.03rem; color: var(--ink); margin-bottom: 1.6rem;
    }}
    .cta-row {{ display: flex; flex-wrap: wrap; gap: 0.7rem; margin-bottom: 2rem; }}
    .cta.live {{
      display: inline-flex; align-items: center; gap: 0.5rem;
      background: var(--sage-deep); color: #fff;
      border: 1.5px solid var(--sage-deep); border-radius: 12px;
      padding: 0.8rem 1.35rem; font-weight: 600; font-size: 0.95rem;
      text-decoration: none;
    }}
    .cta.live:hover {{ filter: brightness(1.08); }}
    .hero-visual {{
      display: flex; align-items: center; justify-content: center; gap: 1.5rem;
      background: var(--sage-tint); border: 1px solid var(--border); border-radius: 18px;
      padding: 1.5rem; margin-bottom: 2.2rem;
    }}
    .hero-visual img.shot {{
      width: min(210px, 48%); height: auto; border-radius: 16px;
      box-shadow: 0 12px 30px rgba(51, 59, 43, 0.16);
    }}
    .hero-visual .shot-meta {{ max-width: 340px; color: var(--muted); font-size: 0.94rem; }}
    .hero-visual .shot-meta strong {{ display: block; color: var(--ink); margin-bottom: 0.35rem; font-size: 1.02rem; }}
    .content-block {{ margin-bottom: 2rem; }}
    .content-block h2 {{
      font-family: Georgia, "New York", serif; font-size: 1.45rem;
      letter-spacing: -0.015em; margin-bottom: 0.75rem;
    }}
    .content-block p {{ color: var(--muted); margin-bottom: 0.75rem; }}
    .content-block ul, .content-block ol {{ padding-left: 1.35rem; color: var(--muted); }}
    .content-block li {{ margin-bottom: 0.55rem; }}
    .content-block strong {{ color: var(--ink); }}
    .content-block a {{ color: var(--sage-deep); }}
    code {{
      font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 0.86em;
      background: var(--border); padding: 0.1em 0.35em; border-radius: 4px;
    }}
    .spec-table-wrap {{ overflow-x: auto; }}
    .spec-table {{ width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }}
    .spec-table th, .spec-table td {{ text-align: left; padding: 0.75rem 0.95rem; border-bottom: 1px solid var(--border); font-size: 0.93rem; vertical-align: top; }}
    .spec-table th {{ color: var(--ink); font-weight: 600; width: 32%; background: rgba(231, 234, 221, 0.45); }}
    .spec-table td {{ color: var(--muted); }}
    .spec-table tr:last-child th, .spec-table tr:last-child td {{ border-bottom: none; }}
    .mini-faq {{ margin-top: 2.2rem; padding-top: 1.8rem; border-top: 1px solid var(--border); }}
    .mini-faq h2 {{ font-family: Georgia, "New York", serif; font-size: 1.4rem; margin-bottom: 0.8rem; }}
    .mini-faq details {{ border-bottom: 1px solid var(--border); padding: 0.85rem 0.1rem; }}
    .mini-faq summary {{ cursor: pointer; font-weight: 600; font-size: 0.98rem; list-style: none; display: flex; justify-content: space-between; gap: 0.6rem; }}
    .mini-faq summary::after {{ content: "+"; color: var(--sage-deep); font-size: 1.2rem; flex-shrink: 0; }}
    .mini-faq details[open] summary::after {{ content: "–"; }}
    .mini-faq details p {{ color: var(--muted); font-size: 0.94rem; padding-top: 0.5rem; }}
    .related {{ margin-top: 2.4rem; padding: 1.4rem; background: var(--card); border: 1px solid var(--border); border-radius: 14px; }}
    .related h3 {{ font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin-bottom: 0.75rem; }}
    .related .related-links {{ display: flex; flex-wrap: wrap; gap: 0.6rem 1.2rem; font-size: 0.94rem; }}
    .related a {{ color: var(--sage-deep); text-decoration: none; font-weight: 600; }}
    .related a:hover {{ text-decoration: underline; }}
    footer {{
      border-top: 1px solid var(--border);
      padding: 2.2rem 1.5rem; text-align: center;
      color: var(--muted); font-size: 0.88rem;
    }}
    footer a {{ color: var(--sage-deep); text-decoration: none; margin: 0 0.2rem; }}
    @media (max-width: 600px) {{
      .hero-visual {{ flex-direction: column; text-align: center; }}
      .hero-visual img.shot {{ width: 190px; }}
    }}
  </style>
</head>
<body>
  <nav>
    <a class="brand" href="/?lang=en"><img src="/icon.png" alt="Lossic icon" width="28" height="28">Lossic</a>
    <div class="links">
      <a href="/?lang=en">Home</a>
      <a href="/faq/">FAQ</a>
      <a href="/releases/">Release notes</a>
      <a href="mailto:tautiu.dev+lossic@gmail.com">Support</a>
    </div>
  </nav>
  <main>
    <span class="eyebrow">{p["eyebrow"]}</span>
    <h1>{p["h1"]}</h1>
    <p class="answer">{p["answer"]}</p>
    <div class="cta-row">
      <a class="cta live" href="{APP_STORE_MAC}">Download for Mac</a>
      <a class="cta live" href="{APP_STORE_IOS}">Download for iPhone &amp; iPad</a>
    </div>
    <div class="hero-visual">
      <img class="shot" src="/hero-phone.webp" alt="Lossic showing lossless FLAC and ALAC albums from Google Drive" width="760" height="1651" loading="lazy">
      <div class="shot-meta">
        <strong>From disc to pocket — zero servers</strong>
        Rip CDs on Mac to FLAC or ALAC, store directly in your own Google Drive (<code>drive.file</code> scope), and stream original bytes on Mac, iPhone, and iPad.
      </div>
    </div>
{sections_html}
    <section class="mini-faq">
      <h2>Frequently asked questions</h2>
{faqs_html}
    </section>
    <aside class="related">
      <h3>More guides</h3>
      <div class="related-links">
{related_html}
        <a href="/faq/">All 14 FAQs →</a>
      </div>
    </aside>
  </main>
  <footer>
    <div>From the maker of <a href="https://foldic.app">Foldic</a>.</div>
    <div><a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a></div>
    <div>© 2026 Lossic</div>
  </footer>
</body>
</html>
'''


def main():
    for p in PAGES:
        out_dir = os.path.join(SITE, p["slug"])
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "index.html")
        html = render(p)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"{out_path}  {len(html.splitlines())} lines")


if __name__ == "__main__":
    main()
