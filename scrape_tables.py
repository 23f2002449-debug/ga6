import re
from playwright.sync_api import sync_playwright

SEEDS = [80, 81, 82, 83, 84, 85, 86, 87, 88, 89]

def main():
    total = 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for seed in SEEDS:
            url = f"https://sanand0.github.io/tdsdata/js_table/?seed={seed}"
            page.goto(url)
            page.wait_for_selector("table")
            cells = page.locator("table td").all_inner_texts()
            seed_total = 0
            for cell_text in cells:
                match = re.search(r"-?\d+(\.\d+)?", cell_text)
                if match:
                    seed_total += float(match.group())
            print(f"seed={seed} sum={seed_total}")
            total += seed_total
        browser.close()
    print(f"TOTAL_SUM={total}")

if __name__ == "__main__":
    main()
