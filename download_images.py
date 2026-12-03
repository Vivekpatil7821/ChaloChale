# Run this ONCE (needs internet):  python download_images.py
# It saves every photo into the images/ folders so the site loads fast.
import os, urllib.request

FILES = [
    ("images/destinations/maldives.jpg", "https://images.unsplash.com/photo-1514282401047-d79a71a590e8?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/swiss-alps.jpg", "https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/santorini.jpg", "https://images.unsplash.com/photo-1570077188670-e3a8d69ac5ff?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/bali.jpg", "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/paris.jpg", "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/dubai.jpg", "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/thailand.jpg", "https://images.unsplash.com/photo-1552465011-b4e21bf6e79a?auto=format&fit=crop&w=600&q=70"),
    ("images/destinations/jaipur.jpg", "https://images.unsplash.com/photo-1599661046289-e31897846e41?auto=format&fit=crop&w=600&q=70"),
    ("images/team/ananya.jpg", "https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=600&q=70"),
    ("images/team/rahul.jpg", "https://images.unsplash.com/photo-1529156069898-49953e39b3ac?auto=format&fit=crop&w=600&q=70"),
    ("images/team/priya.jpg", "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=70"),
    ("images/team/karan.jpg", "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&w=600&q=70"),
    ("images/hero/home.jpg", "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1400&q=60"),
    ("images/hero/destinations.jpg", "https://images.unsplash.com/photo-1488646953014-85cb44e25828?auto=format&fit=crop&w=1400&q=60"),
    ("images/hero/packages.jpg", "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?auto=format&fit=crop&w=1400&q=60"),
    ("images/hero/about.jpg", "https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=1400&q=60"),
    ("images/hero/contact.jpg", "https://images.unsplash.com/photo-1488085061387-422e29b40080?auto=format&fit=crop&w=1400&q=60"),
    ("images/about/our-story.jpg", "https://images.unsplash.com/photo-1469854523086-cc02fe5d8800?auto=format&fit=crop&w=900&q=65")
]

base = os.path.dirname(os.path.abspath(__file__))
ok = 0
for path, url in FILES:
    dest = os.path.join(base, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r, open(dest, "wb") as out:
            out.write(r.read())
        print("saved  ", path); ok += 1
    except Exception as e:
        print("FAILED ", path, "-", e)
print(f"\nDone: {ok}/{len(FILES)} images saved.")
