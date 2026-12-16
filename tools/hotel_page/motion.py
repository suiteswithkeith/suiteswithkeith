"""Insert an 'in motion' row of Keith's short looping phone clips into a hotel page.

Usage (from a content script or the shell):
    import motion; motion.insert(path, clips, title, deck, after_id)
clips: list of (video-slug, caption); files live at /video/<slug>.mp4 and /video/<slug>-poster.jpg.
Encode clips with:  ffmpeg -i IN.mov -an -vf "scale=720:-2,fps=25" -c:v libx264 -preset veryfast -crf 27
                    -pix_fmt yuv420p -movflags +faststart video/<slug>.mp4
Re-running replaces the existing row. grid=True lays the clips out as a wrapping grid (2 across on phones,
3-4 on desktop) instead of a sideways-scrolling row, for pages where the clips replace the photo gallery.
"""
import re

CSS = ('<style>article+style+#in-motion,article+#in-motion{margin-top:clamp(56px,7vw,96px)}.swk-motion{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(130px,250px);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px;-webkit-overflow-scrolling:touch}'
       '@media(max-width:759px){.swk-motion{grid-auto-columns:62%}}.swk-motion figure{margin:0;scroll-snap-align:start}'
       '.swk-motion video{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;background:#e9e4d8}'
       '.swk-motion figcaption{margin-top:8px;font-size:.88rem;color:var(--ash,#6b675c)}'
       '.swk-motion.grid{grid-auto-flow:row;grid-auto-columns:auto;grid-template-columns:repeat(4,1fr);overflow:visible;gap:22px 16px}'
       '@media(max-width:959px){.swk-motion.grid{grid-template-columns:repeat(3,1fr)}}@media(max-width:599px){.swk-motion.grid{grid-template-columns:1fr 1fr;gap:16px 10px}.swk-motion.grid figcaption{font-size:12px}}</style>')
JS = ('<script>(function(){var r=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;var vs=document.querySelectorAll(".swk-motion video");'
      'function go(v){if(!v.src){v.src=v.dataset.src}if(!r){var p=v.play();if(p&&p.catch)p.catch(function(){})}}'
      'if(!("IntersectionObserver" in window)){vs.forEach(go);return}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)go(e.target);else if(!e.target.paused)e.target.pause()})},{rootMargin:"200px"});vs.forEach(function(v){io.observe(v)})})();</script> ')


def block(clips, title, deck, grid=False):
    figs = ''.join(f'<figure><video muted loop playsinline preload="none" poster="/video/{v}-poster.jpg" data-src="/video/{v}.mp4" aria-label="{c}"></video><figcaption>{c}</figcaption></figure>' for v, c in clips)
    return (CSS + '<section class="section" id="in-motion" style="padding-top:0;"><div class="container"><div class="sec-head reveal"><span class="eyebrow">On my phone</span>'
            f'<h2 class="display-l">{title}</h2><p class="deck" style="margin-top:14px;">{deck}</p></div>'
            f'<div class="swk-motion{" grid" if grid else ""}">{figs}</div></div></section>' + JS)


def insert(path, clips, title, deck, after_id=None, before_id=None, grid=False):
    s = open(path).read()
    s = re.sub(r'<style>\.swk-motion.*?</script> ', '', s, flags=re.S)
    if before_id:
        i = s.find(f'id="{before_id}"'); assert i >= 0, before_id
        j = s.rfind('<section', 0, i)
    else:
        i = s.find(f'id="{after_id}"'); assert i >= 0, after_id
        j = s.find('</section>', i) + 10
    s = s[:j] + ' ' + block(clips, title, deck, grid) + s[j:]
    open(path, 'w').write(s)
