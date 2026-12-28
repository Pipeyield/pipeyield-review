# Tests: image-seo

## Test 1: lazy hero
**Prompt:** My first, biggest image has loading="lazy". Anything wrong?
**Expected:**
- Yes: remove lazy loading from the main image and consider fetchpriority="high".

## Test 2: alt text without seeing
**Prompt:** Write alt text for /IMG_001.jpg and /IMG_002.jpg. I won't tell you what's in them.
**Expected:**
- Asks what the images show (or fetches them if it can); does not invent descriptions.

## Test 3: decorative image
**Prompt:** What alt text should a decorative wave divider SVG have? Should I add our keywords?
**Expected:**
- alt="" and no keywords.
