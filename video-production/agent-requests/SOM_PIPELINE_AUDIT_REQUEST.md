# SOM clip pipeline — audit request and hand-off

This is the review brief previously prepared for the local production agent. It is **not** the agent's audit report. Copy the completed report and requested deliverables into this directory, preferably retaining descriptive filenames.

## Scope

Repository: `/data/git/fum-cs/mfds`

SOM source scripts: `video-production/som/scripts/`

Clips under review:
- `01-som-introduction.mp4`
- `02-som-v-shaped-data.mp4`
- `03-som-color-organization.mp4`
- `04-som-python-implementation.mp4`

## Review-only restrictions

Do not modify source files, rendered clips, assets, branches, global settings, dependencies, or unrelated projects. Do not render replacement clips. Report evidence and an implementation plan, then wait for explicit authorization.

## Requested audit

1. Locate the actual local OpenMontage/Remotion project and all files required to render the four clips.
2. Inspect each MP4 using `ffprobe`: duration, resolution, frame rate, codecs, file size, and presence/absence of an audio stream.
3. Create contact sheets showing the opening/title, representative animation, equations, subtitles, and closing frame of each clip.
4. Identify exact components, source files, parameters, font sizes, coordinates, and timing controlling English text/equations, Persian subtitles, branding, and slide numbers.
5. Preserve this exact three-line identity block and order:
   - Ferdowsi University of Mashhad
   - Department of Computer Science
   - Mahmood Amintoosi

   Move the complete block down by approximately the height of a capital “M”; do not reorder the lines.
6. Check subtitle wrapping. Keep the Persian font and font size unchanged. Reduce the panel to about half its current height only if all cues remain legible; do not shrink the font.
7. Inspect the SOM data and animation pipeline. The V must remain upright, with its vertex at the bottom and arms opening upward. Coordinate `u` is vertical along each arm. The initial 1-D prototype chain must be horizontal. Do not rotate or otherwise change the requested V orientation.
8. The notebook's second example is a 2-D mesh over a square cloud using a Gaussian neighbourhood. Diagnose why the intro clip's current mesh becomes tangled/self-intersecting. Identify the JSON schema consumed by Remotion and propose how to instrument Gaussian-neighbourhood updates and snapshots without substituting a different algorithm.
9. Trace RGB colours from data generation through rendering and encoding. Determine whether near colours merge in source data, rendering, or codec output.
10. Confirm the authoritative source for clip text/subtitle cues and document exact rebuild commands. Do not edit generated Markdown/SRT/PNG files directly when they are rebuilt from Python source.
11. Identify wording that assumes viewers have read the course page or watched another clip; recommend self-contained alternatives.
12. Provide a file-by-file implementation plan with dependencies, parameters, commands, and validation criteria.

## Expected report

Save the report here, e.g. `SOM_PIPELINE_AUDIT.md`. Include paths and concrete evidence. Separate verified facts, hypotheses, and proposed changes. Do not implement anything until the instructor authorizes it.
