"""
Web scraper to collect hospitalisation guidance from trusted healthcare websites.
Run this script to update the hospital_data.txt knowledge base with fresh content.

Usage:
    python scrape_data.py

This will scrape content from NHS, Mayo Clinic, and Johns Hopkins Medicine,
then save the cleaned text to hospital_data.txt for use by the AI assistant.
"""

import requests
from bs4 import BeautifulSoup
import time
import os

# ─── Trusted healthcare sources ────────────────────────────────────────────────
URLS = [
    "https://www.nhs.uk/conditions/surgery/",
    "https://www.nhs.uk/conditions/after-an-operation/",
    "https://www.nhs.uk/using-the-nhs/nhs-services/hospitals/going-into-hospital/",
    "https://www.hopkinsmedicine.org/health/treatment-tests-and-therapies/preparing-for-surgery",
    "https://www.hopkinsmedicine.org/health/treatment-tests-and-therapies/going-home-after-surgery",
    "https://www.mayoclinic.org/healthy-lifestyle/consumer-health/in-depth/after-surgery/art-20044536",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

# ─── Fallback knowledge base (used if scraping fails) ─────────────────────────
FALLBACK_CONTENT = """
Hospital Admission and Surgery: Comprehensive Patient Guide

Preparing for Hospital Admission:
Before being admitted to hospital, patients should gather all necessary documentation including
a valid government-issued photo ID, health insurance card and pre-authorisation letters, doctor
referral letter, all previous medical records and test results, a complete list of current
medications with dosages, and emergency contact details for next of kin.

Surgery Preparation Checklist:
Patients preparing for surgery should follow fasting instructions carefully, usually nothing to
eat or drink for 6 to 8 hours before the procedure. Arrange for a responsible adult to drive
you home after the surgery. Stop blood thinners, aspirin, or anti-inflammatory medications as
directed by your surgeon. Remove all jewellery, nail polish, and contact lenses. Pack comfortable
loose clothing, toiletries, and any personal items needed for an overnight stay. Inform your
surgical team of any allergies to medications, latex, or anaesthesia.

During Hospital Stay:
Nursing staff will monitor your vital signs regularly. You will be asked to confirm your identity
and allergy status before any procedure or medication. Ask questions about your care plan and
medications. Physiotherapists may visit to help you begin moving safely after surgery. Your diet
will be managed by the clinical team and progressed as your recovery allows.

Hospital Discharge:
Before leaving hospital you will receive a written discharge summary explaining your diagnosis,
the treatment you received, and instructions for care at home. You will be given prescriptions
for any medications to continue at home. The team will explain how to care for any wounds or
surgical sites. Follow-up appointment dates will be provided. Ensure a responsible adult
accompanies you home, as driving is not permitted after general anaesthesia.

Post-Hospitalisation Recovery at Home:
Follow your discharge instructions carefully. Take all medications exactly as prescribed and
complete the full course of antibiotics even if you feel better. Rest adequately but also
perform gentle movements as advised to prevent blood clots. Eat nutritious meals with adequate
protein to support healing. Stay well hydrated. Monitor your wound for signs of infection such
as increasing redness, swelling, warmth, or discharge. Attend all follow-up appointments.

Warning Signs Requiring Emergency Attention:
Return to hospital or call emergency services immediately if you experience severe chest pain or
shortness of breath, high fever above 38.5 degrees Celsius, signs of infection at any wound site,
severe uncontrolled pain, excessive bleeding, sudden confusion or loss of consciousness, or any
allergic reaction to medications including rash, swelling, or difficulty breathing.

Health Insurance and Claims:
Collect all original hospital bills, receipts, and the discharge summary before leaving. Submit
your insurance claim within 30 days of discharge. Include all lab reports, prescriptions, and
certificates from your treating doctor. Keep photocopies of everything you submit. Contact your
insurance company's helpline if you have queries about cashless settlement or reimbursement.

Medication Safety at Home:
Never skip doses of prescribed medication. Store medicines correctly, away from heat, moisture,
and direct sunlight. Check expiry dates before taking any medicine. Do not take any additional
over-the-counter medicines without confirming they are safe with your doctor, as interactions
can occur. Keep a written list of all your medicines to show at follow-up consultations.
"""


def scrape_url(url: str) -> str:
    """Scrape paragraph text from a given URL."""
    try:
        print(f"  Scraping: {url}")
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove navigation, footer, scripts, and style elements
        for tag in soup(["nav", "footer", "script", "style", "header", "aside"]):
            tag.decompose()

        paragraphs = soup.find_all("p")
        text = "\n".join(
            p.get_text(strip=True)
            for p in paragraphs
            if len(p.get_text(strip=True)) > 40  # skip very short fragments
        )

        return text

    except requests.RequestException as e:
        print(f"  ⚠️  Could not scrape {url}: {e}")
        return ""


def main():
    print("=" * 60)
    print("AI Hospitalisation Assistant — Knowledge Base Builder")
    print("=" * 60)
    print()

    all_text = ""
    successful_scrapes = 0

    for i, url in enumerate(URLS, 1):
        print(f"[{i}/{len(URLS)}] Fetching content...")
        content = scrape_url(url)

        if content:
            all_text += f"\n\n--- Source: {url} ---\n\n{content}"
            successful_scrapes += 1
        else:
            print(f"  Skipping (no content retrieved)")

        # Be polite to the servers
        if i < len(URLS):
            time.sleep(1.5)

    print()

    if successful_scrapes == 0:
        print("⚠️  No content could be scraped (network issue or sites unavailable).")
        print("✅  Using built-in fallback knowledge base instead.")
        all_text = FALLBACK_CONTENT
    else:
        print(f"✅  Successfully scraped {successful_scrapes}/{len(URLS)} sources.")
        # Prepend the local knowledge base too
        if os.path.exists("hospital_data.txt"):
            with open("hospital_data.txt", "r", encoding="utf-8") as f:
                local = f.read()
            all_text = local + "\n\n" + all_text

    # Write combined knowledge base
    output_path = "hospital_data.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(all_text.strip())

    word_count = len(all_text.split())
    print(f"📄  Knowledge base saved to: {output_path}")
    print(f"📊  Total words in knowledge base: {word_count:,}")
    print()
    print("Run the assistant with:  streamlit run app.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
