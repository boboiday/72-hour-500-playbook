"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt."""

import os

ENTRY = """$0 solo dev + AI assistant: free Netlify/Instagram/Facebook; PayPal/Zelle on completion, before handover.
1) H0-12 Instagram DM 30 wedding photographers, no booking link; overnight enquiries lose couples. AI demos from their photos: prices/FAQ+WhatsApp page. Send: 'Hi [Name], your booking page, free to view: [link]. Prices shown, one-tap enquiry. $150 flat, pay only if kept.' Close 1=$150.
2) H12-36 Facebook food-truck groups, DM 30 owners missing lunch phone orders. AI demos QR menu from posted menu; tap sends WhatsApp pre-order. Send: 'Made [Truck] a QR pre-order menu: [link]. Order before queueing. $150 on completion, no monthly fee. Want it live?' Close 1=$150, total $300.
3) H36-72 Instagram DM 30 realtors, linkless listings; buyers bounce. AI demos listing page+mortgage calculator+email lead form. Send: 'Your [street] listing as shareable page+payment calculator: [link]. $200 flat on completion before handover. Keep it?' Close 1=$200. $150+$150+$200=$500 in 72h."""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
