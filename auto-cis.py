import getpass
import re
import time
from playwright.sync_api import sync_playwright

# --- PENGATURAN JAWABAN DEFAULT ---
# Pilihan skala kuesioner di CIS Del: "SS", "S", "CS", "TS", atau "STS"
PILIHAN_JAWABAN = "S"
KOMENTAR_DEFAULT = "Sudah baik."


def isi_satu_kuesioner(page, pilihan, komentar):
    page.wait_for_selector(".iradio_minimal-blue, .radio-inline", timeout=10000)
    time.sleep(1)

    opsi_cocok = page.locator("label.radio-inline").filter(
        has_text=re.compile(rf"^\s*{re.escape(pilihan)}\s*$")
    )

    jumlah = opsi_cocok.count()
    print(f"   -> Menemukan {jumlah} pertanyaan. Memilih '{pilihan}' untuk semua...")

    for i in range(jumlah):
        opsi_cocok.nth(i).click()
        time.sleep(0.1)

    textarea = page.locator("textarea")
    for i in range(textarea.count()):
        if textarea.nth(i).is_visible():
            textarea.nth(i).fill(komentar)

    time.sleep(0.5)
    page.get_by_role("button", name="Submit").click()
    page.wait_for_load_state("networkidle")
    print("   -> Berhasil Submit kuesioner!")


def run():
    print("=== Auto Kuesioner CIS IT Del ===")
    username = input("Masukkan Username CIS : ").strip()
    password = getpass.getpass("Masukkan Password CIS (tidak terlihat saat diketik): ")
    pilihan = input(f"Pilih jawaban skala (SS/S/CS/TS/STS) [Default: {PILIHAN_JAWABAN}]: ").strip().upper()

    if not pilihan:
        pilihan = PILIHAN_JAWABAN

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=False)
        context = browser.new_context(ignore_https_errors=True)
        page = context.new_page()

        try:
            print("\nMembuka halaman login CIS...")
            domain_cis = "https://" + "cis.del.ac.id"
            page.goto(domain_cis + "/user/login")

            page.get_by_role("textbox", name="Username").fill(username)
            page.get_by_role("textbox", name="Password").fill(password)
            page.get_by_role("button", name="Sign In").click()
            page.wait_for_load_state("networkidle")
            print("Login berhasil!")

            url_daftar = page.url

            while True:
                page.wait_for_selector("table tbody tr", timeout=10000)
                time.sleep(1.5)

                baris_aktif = page.locator("table tbody tr").filter(
                    has=page.locator("a[href*='vote-kuesioner']")
                )

                total_kandidat = baris_aktif.count()
                target_link = None

                for i in range(total_kandidat):
                    baris = baris_aktif.nth(i)
                    ikon_merah = baris.locator("[style*='red'], .text-red, .text-danger")
                    if ikon_merah.count() == 0:
                        target_link = baris.locator("a[href*='vote-kuesioner']").first
                        judul = target_link.inner_text().strip()
                        print(f"\nMembuka kuesioner: {judul}")
                        break

                if target_link is None:
                    print("\nSemua kuesioner berstatus 'New' di halaman ini sudah selesai dikerjakan!")
                    break

                target_link.click()
                page.wait_for_load_state("networkidle")

                isi_satu_kuesioner(page, pilihan, KOMENTAR_DEFAULT)

                time.sleep(1.5)
                if "vote-kuesioner" in page.url:
                    page.goto(url_daftar)
                    page.wait_for_load_state("networkidle")

            input("\nSelesai! Tekan ENTER di terminal ini untuk menutup browser...")

        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    run()