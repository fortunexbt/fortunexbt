# fortunexbt GitHub profile

`README.md` renders on https://github.com/fortunexbt. The repo holds only that file and its preview media in `assets/`. There is no build. Commits to `main` go live on push.

## Rules

- Match project copy to fortunexbt.com. Change both in the same task.
- The identity is the handle only. No real name, studio, client sites or location.
- Write what each project does in one or two plain sentences and link to it. Leave out internal counts such as route handlers or test totals.
- GitHub will not play MP4 in a README. Each preview is a `<picture>` with an animated AVIF (or SVG/WebP loop) for desktop, a `.mobile` variant for `max-width: 640px`, and a still WebP as the `<img>` fallback for reduced motion.
- Keep the phone variants under 1 MB combined. Capture at 60 fps and at display speed.
- GitHub's image proxy caches by URL. Give a replaced preview a new filename instead of overwriting it.
- Previews sit in pairs at `width="49%"`. Keep both tags of a pair on one source line, or GitHub stacks them.
- Delete media that the README no longer references in the same commit that drops it.
- Check the rendered profile on desktop and at phone width after pushing.
