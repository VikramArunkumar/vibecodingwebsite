---
name: portfolio-ui-ux
description: Shape the visual design and interaction details of this portfolio website. Use for layout, typography, color, responsive styling, navigation, components, hover states, and rendered UI review; do not use for portfolio content strategy or general code quality.
---

# Portfolio UI/UX

Use this skill for visual and interaction decisions on the portfolio website. Preserve the user's preferences below and keep the implementation separate from portfolio-content decisions and general clean-coding guidance.

## Visual direction

- Aim for a futuristic, polished interface that still feels approachable and calm.
- Use a centered portfolio layout with a clear visual hierarchy and generous section boundaries.
- Balance editorial whitespace with useful information density. Pages should scan quickly without feeling sparse or crowded.
- Prefer a geometric sans-serif for body and interface text. Use monospace accents selectively for headlines, labels, metadata, or section markers.
- Use a restrained futuristic palette. Deep graphite, midnight, or similarly dark neutrals may anchor the interface, with cool electric accents such as cyan, violet, or lime used intentionally for emphasis. Maintain strong text contrast.

## Interaction behavior

- Keep interactions static. Do not add animations, transitions, parallax, autoplay, or decorative motion.
- Make links, buttons, project cards, navigation, and hover states feel relaxed rather than urgent or overly theatrical.
- Use clear affordances and quiet state changes such as color, underline, border, or background shifts. Ensure the same information remains available without hover.
- Prefer conventional navigation and predictable interactions over experimental gestures.

## Accessibility and responsive behavior

- Preserve semantic HTML, keyboard access, visible focus indicators, strong contrast, and responsive layouts.
- Keep the centered layout usable at narrow widths without horizontal scrolling or clipped content.
- Ensure interactive targets remain easy to identify and use on touch screens.
- Respect `prefers-reduced-motion` even though the default interface is static; do not introduce motion as a fallback.

## Implementation boundaries

- Do not invent personal portfolio facts, project outcomes, or professional positioning; use the portfolio-content guidance for those decisions.
- Do not add a design-system abstraction, component library, or animation framework unless the current project has a concrete need for it.
- Keep the visual language consistent across hero, work, experience, background, contact, and footer sections.

## Verification loop

After meaningful UI changes, inspect the rendered site at representative desktop and mobile sizes, such as:

- Desktop: 1440 × 900
- Mobile: 390 × 844

At both sizes, verify:

1. The primary content hierarchy is immediately clear.
2. Navigation and every interactive element are reachable by keyboard and show a visible focus state.
3. Text remains readable, links remain identifiable, and contrast is sufficient.
4. No section creates horizontal overflow, clipped text, or unusable controls.
5. Project, experience, and contact content remains scannable at mobile width.
6. The page remains visually calm because no motion has been introduced.

If a browser or screenshot tool is available, use it for this review. Otherwise, combine the project's existing checks with a careful inspection of responsive CSS and semantic markup, and report that rendered inspection could not be performed.
