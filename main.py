import os

TEXT = """Hour 0-4: Upwork. Buyer: Shopify store owner, checkout button broken, losing orders daily. Deliverable: fix + test checkout end-to-end. Price: $150, paid on delivery. Message: "Hi [name], I spotted the checkout error on [store]. I can fix it today for $150, paid only when it works - free 10-min call?"
Hour 5-24: Fiverr. Buyer: Etsy seller with no product video, low conversion. Deliverable: 30-sec AI-made product video. Price: $100. Message: "Hi, I made a 15-sec sample of your bestseller - full video $100, delivered tomorrow, pay on approval."
Hour 25-48: LinkedIn DM. Buyer: local dentist, Google profile outdated, missing bookings. Deliverable: rewrite profile + reply to 5 reviews. Price: $150. Message: "Hi Dr [name], your Google profile lists old hours - I can fix it and reply to 5 reviews for $150 today."
Hour 49-72: repeat the Upwork fix for a second store, $100. Total: $150+$100+$150+$100 = $500 in 72h, $0 spent."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
