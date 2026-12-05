# Tidies the city-guide FAQ: top questions first, the rest behind "See all".
# Everything stays in the HTML (and in the FAQPage JSON-LD) for SEO.
import re
R = '/home/user/suiteswithkeith/'
TOP = {
  'london': ['Where should I stay on my first trip to London?', 'Which London hotel has the best service?', 'Which London hotel is best for families?',
             'Which London hotel is best for Hyde Park?', 'Does booking through you cost more?'],
  'paris': ['What is the best hotel in Paris?', 'Should I stay on the Left Bank or the Right Bank in Paris?', 'Which Paris hotel is best for first-time visitors?',
            'Which Paris hotels have Eiffel Tower views?', 'Which Paris hotel is best for a honeymoon?'],
}
CSS = ('<style id="faq-tidy">'
 '#faq .vs-faq details{padding:0;border-top:1px solid var(--hairline)}'
 '#faq .vs-faq summary{font-family:var(--display);font-size:1.12rem;line-height:1.35;padding:15px 40px 15px 0}'
 '#faq .vs-faq summary::after{content:"+";top:50%;transform:translateY(-50%);width:24px;height:24px;border:1px solid var(--brass);border-radius:50%;'
 'display:flex;align-items:center;justify-content:center;font-size:15px;line-height:1}'
 '#faq .vs-faq details[open] summary::after{content:"\\2013"}'
 '#faq .vs-faq details p{margin:0 0 18px;font-size:.98rem}'
 '#faq .vs-faq.faq-collapsed details:nth-of-type(n+6){display:none}'
 '#faq .vs-faq.faq-collapsed details:nth-of-type(5){border-bottom:1px solid var(--hairline)}'
 '.faq-more{display:block;margin:26px auto 0;background:none;border:1px solid var(--brass);color:var(--brass,#836229);border-radius:999px;'
 'padding:11px 22px;font-family:var(--font-stamp,var(--stamp));font-size:12px;letter-spacing:.2em;text-transform:uppercase;cursor:pointer}'
 '</style>')
JS = ('<script>(function(){var f=document.querySelector("#faq .vs-faq"),b=document.querySelector("#faq .faq-more");if(!f||!b)return;'
      'var n=f.querySelectorAll("details").length;f.classList.add("faq-collapsed");b.hidden=false;'
      'b.addEventListener("click",function(){var c=f.classList.toggle("faq-collapsed");b.textContent=c?"See all "+n+" questions":"Show fewer";'
      'b.setAttribute("aria-expanded",String(!c));if(c)document.getElementById("faq").scrollIntoView({behavior:"smooth"});});})();</script>')
for page, top in TOP.items():
    p = R + page + '.html'; s = open(p).read()
    s = re.sub(r'<style id="faq-tidy">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<button class="faq-more".*?</button>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var f=document.querySelector\("#faq .vs-faq"\).*?</script>', '', s, flags=re.S)
    i = s.find('<div class="vs-faq'); j = s.find('</div>', i)
    blk = s[i:j]
    head = blk[:blk.find('<details')]
    items = re.findall(r'<details>.*?</details>', blk, flags=re.S)
    q = lambda d: re.sub('<[^>]+>', '', re.search(r'<summary>(.*?)</summary>', d, re.S).group(1))
    first = [d for t in top for d in items if q(d) == t]
    assert len(first) == 5, (page, [q(d) for d in first])
    rest = [d for d in items if d not in first]
    n = len(items)
    new = head + ''.join(first + rest)
    s = s[:i] + new + '</div>' + f'<button class="faq-more" type="button" aria-expanded="false" hidden>See all {n} questions</button>' + CSS + JS + s[j+6:]
    open(p, 'w').write(s); print(page, n)
