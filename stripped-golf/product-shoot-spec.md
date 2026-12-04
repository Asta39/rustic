# STRIPPED product shoot spec

Every product shoot session follows this file. Read it, then `shoot-playbook.md` and `model-reference.md`, before generating anything.

## How the work is split

- **The master session** receives the product photos, commits them to `stripped-golf/products/<product-slug>/source/`, and starts one session per product.
- **Each product session** shoots only its own product, writes only to `stripped-golf/products/<product-slug>/`, and reports back when it is done. It does not edit any other product's folder.

## Deliverables per product

```
stripped-golf/products/<product-slug>/
  source/        the owner's photos (never edited)
  ecommerce/     square 1:1, 2048×2048, web-optimised
  instagram/     4:5, 2160×2700 (4K-class), full quality
  tiktok/        9:16, 2160×3840 (4K), full quality
  details/       close-up detail shots, 4K, 1:1 and 4:5
  notes.md       what was made, what was rejected and why, credits spent
```

| Folder | Size | Format | Quality |
|---|---|---|---|
| `ecommerce/` | 2048×2048 | JPG, sRGB, progressive, plus WebP | JPG quality 82, WebP quality 80. Target under 600 KB each, so the store loads fast |
| `instagram/` | 2160×2700 | JPG, sRGB | Quality 95 |
| `tiktok/` | 2160×3840 | JPG, sRGB | Quality 95 |
| `details/` | 4096×4096 and 2160×2700 | JPG, sRGB | Quality 95 |

Generate every image at 4K first, then export the sizes above from that master. Never upscale a smaller image to fill a size.

## Shot list per product

**Product-only (all products):**
1. Hero: front, three-quarter angle, on a monochrome podium.
2. Back.
3. Side or profile.
4. Flat lay or top-down, where the product suits it.
5. Group or colourway shot, when the product comes in more than one colour.

**Detail close-ups (all products), 4–8 per product:**
- Every logo, label, tag and print, macro.
- Fabric or material texture.
- Zips, buttons, pulls, cuffs, collar, hem, stitching, hardware.
- Anything that makes the product worth its price.

**On model (apparel and accessories, unless the owner says otherwise):**
- 2–3 full-body shots, plus 1–2 waist-up shots.
- One model only (see `model-reference.md`), built from his original photos with the edit method.

## The look: a professional studio, not AI

The bar is a high-end commercial studio shoot (the polished look of Higgsfield-style product campaigns).

- **Set:** seamless backdrop, white or warm light grey. Monochrome podiums and plinths (black, charcoal, grey, white) for product-only shots.
- **Light:** a large soft key light from one side, gentle fill, a subtle rim light to separate the product from the backdrop. Soft, realistic contact shadows. No floating products.
- **Lens feel:** 100mm macro for details at f/8 (everything sharp); 85mm at f/5.6 for product heroes; 85mm at f/4 for model shots.
- **Prompt words to use:** real studio photograph, softbox lighting, true colours, sharp fabric texture, natural contact shadow.
- **Never write:** editorial, cinematic, film grain, dreamy.
- **Colour:** must match the owner's photos. If the owner names a true colour, that wins over their phone photo.

## Accuracy rules (any failure means regenerate)

1. Shape, proportions, colour, panels, seams and hardware match the source photos.
2. Every logo and piece of text matches exactly. Our STRIPPED logo is pasted from `logo-system/` files if the AI distorts it. Other text is quoted exactly in the prompt and checked at full size.
3. Nothing invented: no extra pockets, straps, zips, labels, quilting or prints.
4. No other brands' logos, unless the product itself carries them.
5. For model shots: his face, very deep brown skin tone (never lightened), short coily hair and slim build match the reference.

## Method

- **Product-only:** Nano Banana Pro, attaching the cleanest source photos plus a close-up crop of every logo. Where a shot can be made by editing the owner's photo (cleaning the background, adding a podium), edit rather than generate.
- **Details:** crop from the 4K hero where it is sharp enough. Otherwise generate a macro from the matching source close-up.
- **Model:** Seedream 4.5 using the edit method in `shoot-playbook.md`.
- **Checking:** before anything is sent or committed, zoom-check every final at full size against the source photos. Keep regenerating until each one is right.

## Hand-off

When a product is finished, the session:
1. commits and pushes its folder;
2. writes `notes.md` (finals, rejects and reasons, credits);
3. messages the master session with the folder path, a count per folder, and anything it could not match.
