# Agnes Elisa galaxy in Articulate Rise 360

`agneselisa-galaxy-rise.html` is one self-contained file of about 650 KB. Three.js and the portrait are built in, so it doesn't need a CDN or any other files. Only the Google Fonts load from the internet; without them it falls back to system fonts.

## Option A: host the file and use an Embed block (most reliable)

1. Put `agneselisa-galaxy-rise.html` on any web host that serves HTTPS, for example:
   - your WordPress media library (if it allows .html uploads)
   - GitHub Pages for this repository: once the file is on `main`, its address is `https://<account>.github.io/<repository>/agneselisa-galaxy/rise/agneselisa-galaxy-rise.html`
2. In Rise, add **Multimedia → Embed**.
3. Paste this embed code. It sets a fixed height, which works better than a bare URL:

```html
<iframe src="https://YOUR-HOST/agneselisa-galaxy-rise.html"
        style="width:100%;aspect-ratio:16/9;border:0"
        title="Explore the learning ecosystem"
        allow="fullscreen"></iframe>
```

## Option B: Rise Code block

If your Rise has **Multimedia → Code**, open `agneselisa-galaxy-rise.html` in a text editor (not a browser), select all, copy, and paste it into the block. The block is widescreen 16:9: its height is always 9/16 of its width (for example 1000 × 563 px). Phones, under 760 px wide, use a tall 880 px layout instead, because 16:9 would be too small to use there. If you paste an older copy and the block shows only a thin strip, paste the new file again. At about 650 KB the file may be over the block's size limit. If Rise won't accept it, use Option A or C.

## Option C: Storyline block (works offline and in LMS exports)

1. In Storyline 360: **Insert → Web Object**, then choose the `storyline-web-object` folder. Storyline needs a folder containing `index.html`.
2. Set it to **Display in slide**, size it to the slide, and publish to Review 360.
3. In Rise: **Interactive → Storyline**, then pick that project.

## How it behaves inside a lesson

- **Scrolling:** the mouse wheel scrolls the Rise lesson as usual. It zooms the galaxy only after the learner clicks into the scene, and stops zooming when the pointer leaves it. The + and − buttons zoom too.
- **Phones:** sideways drags rotate the galaxy, and vertical swipes scroll the lesson.
- **Progress:** "Explored N of 11" in the header counts the planets visited, and each one visited gets a check mark. This is saved in the learner's own browser; it is not reported to the LMS.
- **Links:** panel links open agneselisa.net in a new tab.
- **Shape:** widescreen 16:9 on desktop and tablets; 880 px tall on phones. To change it, edit the line under `BLOCK SHAPE IN RISE` near the top of the file: `--rise-ratio:16/9` (for example `4/3` for taller) and `--rise-h-phone` for phones. On short blocks the intro text is hidden (Start tour stays in the header), and while a planet is open the section buttons hide so the panel gets the full height.
- **Section buttons:** all 11 show at once, wrapping onto a second row when needed. Phones keep one row you can swipe.

## Rebuilding after edits

Edit `agneselisa-galaxy/index.html`, then from the repository root run:

```
python3 agneselisa-galaxy/build-rise.py
```

This regenerates both `agneselisa-galaxy-rise.html` and `storyline-web-object/index.html`.
