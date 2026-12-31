import sys,subprocess,os
from playwright.sync_api import sync_playwright
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{o}'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920})
    g.add_init_script('window.BANDS='+open('bands.json').read()); g.goto('file:///home/claude/w/v2/v.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    for f in range(a,b):
        g.evaluate(f'new Promise(r=>{{seek({f/30});requestAnimationFrame(r)}})'); ff.stdin.write(g.screenshot(type='jpeg',quality=92))
ff.stdin.close(); assert ff.wait()==0; os.rename('tmp_'+o,o)
