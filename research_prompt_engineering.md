# Research: High-Fashion Prompt Engineering for Modern Diffusion Models

## 1. Model-Specific Prompting Logic

### FLUX (1, 2, Klein 9B)
- **Architecture:** Flow-based / MMDiT.
- **Style:** Natural Language.
- **Strategy:** Use descriptive, full-sentence paragraphs. Avoid "tag-clouds" (e.g., avoid "8k, masterpiece"). Front-load the most important visual elements.
- **Klein 9B (Edit):** Use technical post-processing terms ("gamma correction", "micro-contrast").

### QWEN-IMAGE (2512 & Edit 2511)
- **Architecture:** MMDiT.
- **Style:** Positional/Structured.
- **Strategy:** [Subject] $\rightarrow$ [Details] $\rightarrow$ [Environment] $\rightarrow$ [Technicals].
- **Edit Mode:** Use command-style prompts and always include the anchor phrase: "Keep everything else unchanged."

### IDEOGRAM 4 (Open Source / OSS)
- **Architecture:** Trained exclusively on **Structured JSON Captions**.
- **Style:** JSON-Structured Object.
- **Strategy:** While plain text works, providing a JSON string is the only way to achieve professional-grade control, spatial layout, and style fidelity.
- **JSON Schema Requirements:**
  1. `high_level_description`: A concise summary of the scene.
  2. `style_description`: 
     - `aesthetics`: Tone/Mood keywords.
     - `lighting`: Specific lighting conditions.
     - `photo`: Camera specs (Lens, focal length, angle).
     - `medium`: (e.g., "photograph").
     - `color_palette`: A list of hex codes.
  3. `compositional_deconstruction`: 
     - `background`: Detailed environment description.
     - `elements`: A list of objects containing:
       - `type`: (e.g., "obj").
       - `bbox`: Bounding box coordinates `[ymin, xmin, ymax, xmax]`.
       - `desc`: Detailed description of the specific element.
- **Key Trigger:** The model treats the JSON keys as direct control signals for the diffusion process.


### KREA2 / ZIMAGE
- **Architecture:** Enhancer-based.
- **Style:** Keyword-Rich.
- **Strategy:** Blend descriptive phrases with high-end aesthetic keywords (e.g., "Editorial photography").

---

## 2. The "Haute Couture" System Prompt (V2)
(Refer to the improved prompt provided in the chat history for the full text. It uses a **Design Matrix** [Material $\rightarrow$ Silhouette $\rightarrow$ Detail $\rightarrow$ Layer] to ensure variety.)

---

## 3. Prompt Logic Matrix for LLM Translation

| Target Model | Logic | Forbidden | Key Trigger |
| :--- | :--- | :--- | :--- |
| **Flux** | Natural Paragraph | Tags/Keywords | "Shot on [Camera]" |
| **Qwen** | Structured/Literal | Poetic/Vague | "Precise", "Symmetrical" |
| **Qwen-Edit** | Command/Filter | Scene Redescription | "Keep everything else unchanged" |
| **Ideogram** | Layout/Graphic | Narrative | "Centered", "Serif font" |
| **Krea/Zimage**| Aesthetic-Rich | Long Sentences | "Editorial", "8k" |
