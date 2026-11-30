# Visual Brand Specifications (Default Dark Obsidian + Cyan Theme)

## Contents

- [Authoritative Brand System](#authoritative-brand-system)
- [Color Palette Tokens](#color-palette-tokens)
- [Typography and Surface Texture](#typography-and-surface-texture)
- [Vector Iconography and Layout Geometry](#vector-iconography-and-layout-geometry)
- [Mandatory 3 Visual Variation Blueprints](#mandatory-3-visual-variation-blueprints)
- [Cross-LLM Portability Fallback](#cross-llm-portability-fallback)
- [Negative Visual Constraints](#negative-visual-constraints)
- [Clean Export and Zero C2PA Verification](#clean-export-and-zero-c2pa-verification)

## Authoritative Brand System

Every visual in `linkedin-post-engine` uses the included Dark Obsidian + Cyan + Warm Off-White Cream visual system by default, or swaps in the creator's custom brand hex colors saved in `references/user_profile.md` (`VISUAL_BRAND_PALETTE`). All default brand tokens (hex palette, typography, speckle texture, vector geometry, and 3 variation blueprints) are completely self-contained inside this reference file with zero runtime dependency on external cloud folders or remote brand assets. Visuals must look like deliberate Adobe Illustrator or Adobe Photoshop studio exports, never generic AI-generated stock art.

## Color Palette Tokens

| Token Name | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Deep Obsidian Canvas** | `#070B12` to `#0E1726` | Primary dark gradient background for diagrams, cards, and studio portraits. |
| **Cool Slate Cyan Speckle** | `#8AB8C8` at 14 to 16% opacity | Fine subtle grain/speckle texture blended across the obsidian canvas. |
| **Electric Cyan Accent** | `#06B6D4` | Primary highlight borders, subtle icon/arrow under-glow, active node accent. |
| **Cyan Teal Accent** | `#22D3EE` | Bottom-left geometric dot matrix, secondary metric highlights, callout underlines. |
| **Pure White Vector** | `#FFFFFF` / `#F0FAFF` | Uniform vector icons, equal-gap connecting arrows, high-contrast display headlines. |
| **Warm Off White Cream** | `#E8E4DC` | Wardrobe contrast in builder portraits and warm editorial card contrast blocks. |

When a user specifies custom hex colors in `references/user_profile.md`, map their primary background, primary accent, secondary accent, and contrast surface directly onto these token roles while preserving layout geometry, typography hierarchy, and negative constraints.

## Typography and Surface Texture

- **Display Headlines**: Bold 7.5 degree slanted rounded uppercase distressed display lettering in Gagalin / Lilita One stamp style. Letters are solid `#FFFFFF` with subtle dark ink speckles inside the letterforms for tactile print grit.
- **Technical Labels and Subheads**: `Barlow Condensed Medium` in clean uppercase or title case, high legibility over `#070B12`.
- **Body and Annotations**: Clean geometric sans-serif (`Inter`) in `#F0FAFF` or muted slate `#CBD5E1` for secondary captions.
- **Geometric Dot Matrix**: Crisp cyan teal (`#22D3EE`) dot grid anchored in the bottom-left corner of cards to unify the series identity.
- **Background Texture**: Fine `#8AB8C8` speckle grain at 14 to 16% opacity over the `#070B12` to `#0E1726` gradient so dark backgrounds feel tactile rather than flat black.

## Vector Iconography and Layout Geometry

- **7-Icon Signature Motif**: Uniform square-bounded white vector icons representing a 7-stage engineering loop: `Idea`, `Brief`, `Workflow`, `Skills`, `MCP`, `Audit`, `Live` (adapt node labels to match the post topic).
- **Illustrator Alignment**: Every icon occupies an identical square bounding box, identical center-to-center spacing, and equal left/right gaps around crisp `#F0FAFF` arrows with subtle `#06B6D4` under-glow.
- **Safe Margins**: Maintain at least 8% outer margin on all four edges so LinkedIn feed crops never clip headlines or dot matrices.
- **Recommended Export Dimensions**: Default `1200 x 1200 px` (square feed card), or `1080 x 1350 px` (4:5 vertical feed card when requested). When Variation 2 is rendered via optional sibling skill `linkedin-visual-studio` `metric-card`, use `1080 x 1080 px` (not `1200x1200`).

## Mandatory 3 Visual Variation Blueprints

Draft all 3 prompts silently in the background, then produce all 3 visuals (using image generation when available, or the portability fallback below):

### Variation 1: Illustrator Vector Pipeline / Diagram Card

- **Format**: Default `1200 x 1200 px` (or `1080 x 1350 px`) clean vector infographic.
- **Composition**: Deep Obsidian (`#070B12` to `#0E1726`) canvas with fine `#8AB8C8` (15% opacity) speckle texture, crisp `#FFFFFF` uniform vector pipeline nodes (drawing from the 7-icon motif or a 3 to 5 step workflow architecture matching the post), equal-gap `#F0FAFF` arrows, `#06B6D4` active-stage highlight, `Barlow Condensed Medium` step labels, and bottom-left `#22D3EE` dot matrix.
- **Best for**: Architecture explanations, `n8n` error-handling flows, `mcp` tool pipelines, and skill execution loops.

### Variation 2: Photoshop-grade Editorial Split or Metric Proof Card

- **Format**: Default `1200 x 1200 px` (or `1080 x 1350 px`) high-contrast editorial card; `1080 x 1080 px` when rendered via optional sibling skill `linkedin-visual-studio` `metric-card`.
- **Composition**: Bold 7.5 degree slanted rounded uppercase distressed white headline (Gagalin / Lilita One stamp style with subtle dark ink speckles) at top or left; structured metric proof panel or clean before/after split card using `#0E1726` surface cards with 1px `#06B6D4` borders, `#E8E4DC` warm off-white cream callout badge for contrast, and `#22D3EE` bottom-left dot matrix.
- **Best for**: Concrete numbers (such as workflow counts, uptime benchmarks, or cost deltas), strong hooks, and operational proof.

### Variation 3: Candid DSLR Builder Portrait (Default) OR Whiteboard / MS Paint Humor Variant

Default to **Mode A**; switch to **Mode B** only when the user asks for light builder humor or a contrarian tone:

- **Mode A (Default Technical / Founder Tone, Candid DSLR Builder Portrait)**: Natural 35mm DSLR studio/workspace portrait of a technical builder wearing a Warm Off White Cream (`#E8E4DC`) textured overshirt or sweater against a moody Deep Obsidian (`#070B12`) workspace backdrop with subtle cool slate cyan (`#8AB8C8`) rim lighting and shallow depth of field. Clean, authentic, zero text overlay clutter.
- **Mode B (Humor / Contrarian Override, Whiteboard or MS Paint Humor Variant)**: Deliberately crisp, high-contrast hand-drawn dark-slate whiteboard or deadpan MS Paint-style 2-panel comparison diagram mocking an everyday automation pain point (such as "asking the LLM nicely" vs "exit 1 python linter"), accented with `#22D3EE` cyan marker strokes and `#E8E4DC` chalk-cream lines so it stays cohesive with the brand while landing the joke.

## Cross-LLM Portability & Honest C2PA Guidance

When `linkedin-post-engine` runs across different LLM environments:

1. **Native image generation available (e.g., Gemini Chat)**: Generate all 3 visuals immediately locked to the active palette and label each `(c2pa=unverified in Gemini Chat; strip metadata locally before LinkedIn upload)`.
2. **No image generation available**: Deliver all unrenderable variations as clean ready-to-run prompts labeled `(c2pa=n/a, prompt only)` (or use optional sibling skill `linkedin-visual-studio` to output pure HTML/SVG artboards).
3. **Strict honesty rule**: Never falsely print `(c2pa=False)` when no local verification occurred.

## Negative Visual Constraints

Never include any of the following in any generated visual:

- Personal name watermarks or creator name text stamped on banners or hero covers.
- Third-party vendor or tool logos (no n8n, OpenAI, Anthropic, GitHub, or Docker logos on hero graphics).
- Neon AI cliches (glowing blue brains, sci-fi humanoid robots, holographic floating HUDs, green matrix rain, or purple-pink cyberpunk gradients).
- Tiny unreadable body paragraphs inside feed images (keep on-image copy to headline plus short labels).
- Unstripped C2PA Content Credentials or JUMB metadata chunks when uploading AI-generated images to LinkedIn.

## Clean Export and C2PA Metadata Guidance

AI image generators often embed C2PA / JUMBF metadata chunks (`caBX`, `jumb`, `c2pa`), which trigger LinkedIn's visible `CR` (Content Credentials) badge on feed images.

- If you generate raster PNGs inside a chat interface (such as Gemini Chat), label them `(c2pa=unverified in Gemini Chat; strip metadata locally before LinkedIn upload)` and re-save or strip metadata locally before uploading to LinkedIn.
- If you export pure HTML/SVG artboards via `linkedin-visual-studio` and print to PDF locally, no AI-generator C2PA chunks are added.
