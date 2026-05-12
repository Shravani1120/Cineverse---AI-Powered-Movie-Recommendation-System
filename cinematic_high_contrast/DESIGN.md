---
name: Cinematic High-Contrast
colors:
  surface: '#200f0b'
  surface-dim: '#200f0b'
  surface-bright: '#4a342f'
  surface-container-lowest: '#1a0a06'
  surface-container-low: '#291712'
  surface-container: '#2d1b16'
  surface-container-high: '#392520'
  surface-container-highest: '#45302a'
  on-surface: '#fddbd3'
  on-surface-variant: '#e8bdb3'
  inverse-surface: '#fddbd3'
  inverse-on-surface: '#402b26'
  outline: '#ae887f'
  outline-variant: '#5e3f38'
  surface-tint: '#ffb4a2'
  primary: '#ffb4a2'
  on-primary: '#621100'
  primary-container: '#ff562c'
  on-primary-container: '#560e00'
  inverse-primary: '#b42800'
  secondary: '#c8c6c5'
  on-secondary: '#313030'
  secondary-container: '#474746'
  on-secondary-container: '#b7b5b4'
  tertiary: '#a6c8ff'
  on-tertiary: '#003060'
  tertiary-container: '#2d91ff'
  on-tertiary-container: '#002a54'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#ffdad2'
  primary-fixed-dim: '#ffb4a2'
  on-primary-fixed: '#3c0700'
  on-primary-fixed-variant: '#8a1d00'
  secondary-fixed: '#e5e2e1'
  secondary-fixed-dim: '#c8c6c5'
  on-secondary-fixed: '#1c1b1b'
  on-secondary-fixed-variant: '#474746'
  tertiary-fixed: '#d5e3ff'
  tertiary-fixed-dim: '#a6c8ff'
  on-tertiary-fixed: '#001c3b'
  on-tertiary-fixed-variant: '#004787'
  background: '#200f0b'
  on-background: '#fddbd3'
  surface-variant: '#45302a'
typography:
  display-lg:
    fontFamily: Spline Sans
    fontSize: 48px
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Spline Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  title-sm:
    fontFamily: Spline Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: '1.4'
  body-md:
    fontFamily: Spline Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-caps:
    fontFamily: Spline Sans
    fontSize: 12px
    fontWeight: '700'
    lineHeight: '1.0'
    letterSpacing: 0.1em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-margin: 24px
  gutter: 16px
  card-gap: 20px
---

## Brand & Style
The design system is engineered to evoke the immersive, high-stakes atmosphere of a modern cinema. The brand personality is authoritative and theatrical, prioritizing content discovery through a "dark room" philosophy where the interface recedes to let cinematography shine. 

The visual style is **High-Contrast / Bold** with subtle **Glassmorphism** used sparingly for overlays. It leverages heavy blacks and vibrant accents to create a premium, editorial feel that targets cinephiles and casual viewers alike. This design system aims for a "lean-back" experience that feels sleek, fast, and distinctly modern.

## Colors
The palette is rooted in a "Pure Black" foundation to maximize the contrast of the high-energy primary accent. 

- **Primary:** A vibrant 'Action Orange-Red' used exclusively for calls-to-action, interactive states, and critical branding elements.
- **Neutrals:** A tiered system of deep grays. The background is near-black to eliminate light bleed, while surfaces use a slightly lighter charcoal to establish depth.
- **Semantic:** Success and Warning states are handled via tonal shifts of the primary color or high-saturation secondary accents to maintain the cinematic intensity.

## Typography
This design system utilizes **Spline Sans** for its geometric clarity and dynamic character, which excels in high-contrast environments. 

Headlines are set with heavy weights and tight letter-spacing to mimic movie title cards. Body text prioritizes legibility with generous line height against the dark background. A specialized "Label-Caps" style is used for metadata (e.g., Genre, Year, Rating) to provide a clear hierarchy without cluttering the visual field.

## Layout & Spacing
The layout follows a **fluid grid** model with a strictly enforced 8px rhythmic scale. On mobile and tablet, content adheres to a 4 or 8 column structure, while desktop expands to a 12-column grid.

Spacing is used to create "visual breathing room" between high-intensity movie posters. Large horizontal margins (24px+) are used to contain the cinematic carousels, ensuring the eye is funneled toward the center of the screen.

## Elevation & Depth
Depth is conveyed through **Tonal Layers** supplemented by **Ambient Shadows**. Because the background is pure black, elevation is indicated by shifting the surface color to a lighter gray rather than relying solely on shadows.

- **Level 0 (Background):** Pure black (#050505).
- **Level 1 (Cards/Navigation):** Dark Charcoal (#121212).
- **Level 2 (Modals/Popovers):** Slate Gray (#1A1A1A) with a soft, 20% opacity black shadow (0px 8px 24px) to provide a "floating" effect over the content.
- **Overlays:** A subtle 10px backdrop blur is applied to navigation bars and floating headers to maintain context of the background imagery.

## Shapes
The shape language is **Rounded**, balancing the aggressive typography with a sense of modern softness. 

- **Standard Elements:** Buttons and input fields use a 0.5rem (8px) radius.
- **Content Containers:** Movie poster cards and thumbnails use a 1rem (16px) radius to create a distinct frame for the media.
- **Interactive Chips:** Genre tags and filters utilize a fully pill-shaped (rounded-full) geometry to distinguish them from functional UI components.

## Components
- **Buttons:** Primary buttons are solid 'Action Orange-Red' with white bold text. Secondary buttons are ghost-style with a 1px white or gray border.
- **Cards:** The core of the design system. Movie cards use a 2:3 aspect ratio with a subtle inner glow on hover. Titles and metadata are often placed in a gradient-overlay footer within the card.
- **Chips:** Small, pill-shaped elements used for "HD", "4K", or "Top 10" badges, utilizing high-contrast backgrounds (White or Primary).
- **Input Fields:** Minimalist dark fields with a bottom-border focus state in the primary color.
- **Progress Bars:** Thin, high-intensity lines used for "Resume Watching" states, placed at the very bottom edge of movie cards.
- **Play FAB:** A floating action button with a large icon, using the primary color to signify the core user intent.