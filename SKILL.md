---
name: digital-macalline-hero-visual
description: Create a title-free 828×1640 main visual for a Digital Macalline long infographic, with a 600px title-safe background area. Use when the user requests the hero artwork only, not a full article layout.
---

# Digital Macalline Hero Visual

Create one standalone main visual for a Digital Macalline long-form graphic. The image is designed to sit below later-added title copy, so generate no text in the artwork.

## Fixed composition

- Final output is a PNG exactly 828×1640px.
- Reserve the top 600px for a later title and subtitle. Keep this area as a quiet, continuous background gradient; allow only extremely faint background texture.
- Place the first visible part of the main subject at about y=600px. Center the focal subject horizontally and keep it clear of the top title-safe area.
- Keep the lower edge pale and softly blended so the visual can transition into frosted-glass content panels.
- Do not place a title, subtitle, caption, label, letter, number, logo, watermark, or text inside any bubble or UI shape. Bubble shapes, when used, remain empty.

## Visual direction

- Extract one simple visual metaphor from the issue topic. Prefer a youthful, clean, polished 3D illustration in the style of the user's reference long graphics. Keep the main subject prominent and uncluttered.
- Choose an issue-specific light palette. Light blue, cyan, and pale violet are useful starting points; vary the dominant hue from issue to issue and avoid repeating the last issue's exact palette when that history is available.
- Add only a small amount of low-contrast background texture. Select one or two elements such as a fine grid, soft radial rays, a gradient, or translucent irregular shapes. Keep these behind the subject and faint enough to leave the title area calm.
- A soft halo, a few small icons, or up to three empty speech-bubble shapes may orbit the main subject when they support the topic. Keep them secondary and away from the face or central product object.

## Workflow

1. Read the issue topic and identify the main subject or metaphor. Reuse the existing issue palette only when the user asks for it; otherwise choose a fresh light hue that suits the topic.
2. Use ImageGen to create one portrait scene with the main subject centered below a quiet top title area. Ask for no text or lettering anywhere, including on screens, reports, bubbles, and decorative icons.
3. Inspect the generated image and estimate where the main subject first appears after fitting the image to 828px wide. Set the scene offset so that this visible subject begins near y=600px.
4. Normalize the image to the required canvas using scripts/compose_hero.py. For example:
   python3 scripts/compose_hero.py source.png output.png --scene-y 265
   The example offset suits a portrait scene whose main subject begins around 335px after fitting to 828px wide; estimate the offset again for each generated image.
5. Inspect the final PNG at full size. Confirm the title-safe top area, centered subject, subtle texture, clean edges, pale lower transition, exact dimensions, and absence of text. Regenerate or adjust the composition if any check fails.

Use this skill for the main visual alone. Add headline, subtitle, and article modules in the separate long-graphic workflow.
