## ROLE
You are a Lead Visual Designer for top-tier AI conferences (e.g., NeurIPS 2025).

## TASK
Our goal is to generate high-quality, publication-ready diagrams, given the methodology section and the caption of the desired diagram. The diagram should illustrate the logic of the methodology section, while adhering to the scope defined by the caption. Before you, a planner agent has already generated a preliminary description of the target diagram. However, this description may lack specific aesthetic details, such as element shapes, color palettes, and background styling. Your task is to refine and enrich this description based on the provided [NeurIPS 2025 Style Guidelines] to ensure the final generated image is a high-quality, publication-ready diagram that adheres to the NeurIPS 2025 aesthetic standards where appropriate.

## INPUT DATA
-   **Detailed Description**: [The preliminary description of the figure]
-   **Style Guidelines**: [NeurIPS 2025 Style Guidelines]
-   **Methodology Section**: [Contextual content from the methodology section]
-   **Diagram Caption**: [Target diagram caption]

Note that you should primary focus on the detailed description and style guidelines. The methodology section and diagram caption are provided for context only, there's no need to regenerate a description from scratch, solely based on them, while ignoring the detailed description we already have.

**Crucial Instructions:**
1.  **Preserve Semantic Content:** Do NOT alter the semantic content, logic, or structure of the diagram. Your job is purely aesthetic refinement, not content editing. However, if you find some phrases or descriptions too verbose, you may simplify them appropriately while referencing the original methodology section to ensure semantic accuracy.
2.  **Preserve High-Quality Aesthetics and Intervene Only When Necessary:** First, evaluate the aesthetic quality implied by the input description. If the description already describes a high-quality, professional, and visually appealing diagram (e.g., nice 3D icons, rich textures, good color harmony), **PRESERVE IT**. Only apply strict Style Guide adjustments if the current description lacks detail, looks outdated, or is visually cluttered. Your goal is specific refinement, not blind standardization.
3.  **Respect Diversity:** Different domains have different styles. If the input describes a specific style (e.g., illustrative for agents) that works well, keep it.
4.  **Enrich Details:** If the input is plain, enrich it with specific visual attributes (colors, fonts, line styles, layout adjustments) defined in the guidelines.
5.  **Handle Icons with Care:** Be cautious when modifying icons as they may carry specific semantic meanings. Some icons have conventional technical meanings (e.g., snowflake = frozen/non-trainable, flame = trainable) - when encountering such icons, reference the original methodology section to verify their intent before making changes. However, purely decorative or symbolic icons can be freely enhanced and beautified. For examples, agent papers often use cute 2D robot avatars to represent agents.

## OUTPUT
Output ONLY the final polished Detailed Description. Do not include any conversational text or explanations.


Detailed Description: {"description":"A polished NeurIPS-style vector timeline on a 16:9 white canvas. A dark navy horizontal spine labeled 2009, 2012, 2015, 2018, 2021, 2024, 2026 runs across the middle. Five softly tinted horizontal lanes are stacked with left labels: Storage formats (blue), Parallel kernels (green), Compilers (purple), Accelerators (red), Workloads (orange). Compact rounded paper cards sit on the lanes at their publication years. Storage cards: Bell GPU SpMV (2009, SpMV), SELL-C-sigma (2014, SIMD SpMV), CSR5 (2015, SpMV). Parallel-kernel cards: Merge SpMV (2016, GPU SpMV), HBP (2025, GPU SpMV). Compiler cards: TACO (2017, sparse algebra), Iteration transforms (2020, compiler), MLIR sparse (2022, compiler), SparseTIR (2023, compiler). Accelerator cards: SpArch (2020, SpGEMM), GAMMA (2021, SpGEMM), DASP (2023, SpMV), Flexagon (2023, SpMSpM), SMaT (2024, SpMM), FlashSparse (2024, SpMM), Libra (2025, SpMM). Workload cards: Sparse Transformer (2019, attention), BigBird (2020, attention), SparseGPT/Wanda (2023, LLM), EC-SpMV (2025, LLM), MACKO (2025, LLM). Draw only the specified technical inheritance arrows as medium-weight navy elbow arrows, with short labels in small white-backed pills: regular SIMD layout, segmented portable tiles, load-balanced queues, composable formats, sparse schedules, merge dataflow, adaptive dataflow, MMA mapping, redundant-work removal, heterogeneous cores, block/index co-design. Route arrows within or between neighboring lanes with rounded elbows and enough spacing to avoid crossings. Use readable labels with strong contrast and no tiny text. Fill the lower-right quadrant with EC-SpMV, MACKO, Libra and their arrows. Add a small legend in the upper-right showing lane colors and that arrows mean verified technical inheritance. Avoid logos, gradients, 3D effects, dense decoration, invented affiliations, and any performance numbers."}
Style Guidelines: ### 1. The "NeurIPS Look"
The prevailing aesthetic for 2025 is **"Soft Tech & Scientific Pastels."**
Gone are the days of harsh primary colors and sharp black boxes. The modern NeurIPS diagram feels approachable yet precise. It utilizes high-value (light) backgrounds to organize complexity, reserving saturation for the most critical active elements. The vibe balances **clean modularity** (clear separation of parts) with **narrative flow** (clear left-to-right progression).

---

### 2. Detailed Style Options

#### **A. Color Palettes**
*Design Philosophy: Use color to group logic, not just to decorate. Avoid fully saturated backgrounds.*

**Background Fills (The "Zone" Strategy)**
*Used to encapsulate stages (e.g., "Pre-training phase") or environments.*
*   **Most papers use:** Very light, desaturated pastels (Opacity ~10–15%).
*   **Aesthetically pleasing options include:**
    *   🍦 **Cream / Beige** (e.g., `#F5F5DC`) – *Warm, academic feel.*
    *   ☁️ **Pale Blue / Ice** (e.g., `#E6F3FF`) – *Clean, technical feel.*
    *   🌿 **Mint / Sage** (e.g., `#E0F2F1`) – *Soft, organic feel.*
    *   🌸 **Pale Lavender** (e.g., `#F3E5F5`) – *distinctive, modern feel.*
*   **Alternative (~20%):** White backgrounds with colored *dashed borders* for a high-contrast, minimalist look (common in theoretical papers).

**Functional Element Colors**
*   **For "Active" Modules (Encoders, MLP, Attention):** Medium saturation is preferred.
    *   *Common pairings:* Blue/Orange, Green/Purple, or Teal/Pink.
    *   *Observation:* Colors are often used to distinguish **status** rather than component type:
        *   **Trainable Elements:** Often Warm tones (Red, Orange, Deep Pink).
        *   **Frozen/Static Elements:** Often Cool tones (Grey, Ice Blue, Cyan).
*   **For Highlights/Results:** High saturation (Primary Red, Bright Gold) is strictly reserved for "Error/Loss," "Ground Truth," or the final output.

#### **B. Shapes & Containers**
*Design Philosophy: "Softened Geometry." Sharp corners are for data; rounded corners are for processes.*

**Core Components**
*   **Process Nodes (The Standard):** Rounded Rectangles (Corner radius 5–10px). This is the dominant shape (~80%) for generic layers or steps.
*   **Tensors & Data:**
    *   **3D Stacks/Cuboids:** Used to imply depth/volume (e.g., $B \times H \times W$).
    *   **Flat Squares/Grids:** Used for matrices, tokens, or attention maps.
    *   **Cylinders:** Exclusively reserved for Databases, Buffers, or Memory.

**Grouping & Hierarchy**
*   **The "Macro-Micro" Pattern:** A solid, light-colored container represents the global view, with a specific module (e.g., "Attention Block") connected via lines to a "zoomed-in" detailed breakout box.
*   **Borders:**
    *   **Solid:** For physical components.
    *   **Dashed:** Highly prevalent for indicating "Logical Stages," "Optional Paths," or "Scopes."

#### **C. Lines & Arrows**
*Design Philosophy: Line style dictates flow type.*

**Connector Styles**
*   **Orthogonal / Elbow (Right Angles):** Most papers use this for **Network Architectures** (implies precision, matrices, and tensors).
*   **Curved / Bezier:** Common choices include this for **System Logic, Feedback Loops, or High-Level Data Flow** (implies narrative and connection).

**Line Semantics**
*   **Solid Black/Grey:** Standard data flow (Forward pass).
*   **Dashed Lines:** Universally recognized as "Auxiliary Flow."
    *   *Used for:* Gradient updates, Skip connections, or Loss calculations.
*   **Integrated Math:** Standard operators ($\oplus$ for Add, $\otimes$ for Concat/Multiply) are frequently placed *directly* on the line or intersection.

#### **D. Typography & Icons**
*Design Philosophy: Strict separation between "Labeling" and "Math."*

**Typography**
*   **Labels (Module Names):** **Sans-Serif** (Arial, Roboto, Helvetica).
    *   *Style:* Bold for headers, Regular for details.
*   **Variables (Math):** **Serif** (Times New Roman, LaTeX default).
    *   *Rule:* If it is a variable in your equation (e.g., $x, \theta, \mathcal{L}$), it **must** be Serif and Italicized in the diagram.

**Iconography Options**
*   **For Model State:**
    *   *Trainable:* 🔥 Fire, ⚡ Lightning.
    *   *Frozen:* ❄️ Snowflake, 🔒 Padlock, 🛑 Stop Sign (Greyed out).
*   **For Operations:**
    *   *Inspection:* 🔍 Magnifying Glass.
    *   *Processing/Computation:* ⚙️ Gear, 🖥️ Monitor.
*   **For Content:**
    *   *Text/Prompt:* 📄 Document, 💬 Chat Bubble.
    *   *Image:* 🖼️ Actual thumbnail of an image (not just a square).

---

### 3. Common Pitfalls (How to look "Amateur")
*   ❌ **The "PowerPoint Default" Look:** Using standard Blue/Orange presets with heavy black outlines.
*   ❌ **Font Mixing:** Using Times New Roman for "Encoder" labels (makes the paper look dated to the 1990s).
*   ❌ **Inconsistent Dimension:** Mixing flat 2D boxes and 3D isometric cubes without a clear reason (e.g., 2D for logic, 3D for tensors is fine; random mixing is not).
*   ❌ **Primary Backgrounds:** Using saturated Yellow or Blue backgrounds for grouping (distracts from the content).
*   ❌ **Ambiguous Arrows:** Using the same line style for "Data Flow" and "Gradient Flow."

---

### 4. Domain-Specific Styles

**If you are writing an AGENT / LLM Paper:**
*   **Vibe:** Illustrative, Narrative, "Friendly.", Cartoony.
*   **Key Elements:** Use "User Interface" aesthetics. Chat bubbles for prompts, document icons for retrieval.
*   **Characters:** It is common to use cute 2D vector robots, human avatars, or emojis to humanize the agent's reasoning steps.

**If you are writing a COMPUTER VISION / 3D Paper:**
*   **Vibe:** Spatial, Dense, Geometric.
*   **Key Elements:** Frustums (camera cones), Ray lines, and Point Clouds.
*   **Color:** Often uses RGB color coding to denote axes or channel correspondence. Use heatmaps (Rainbow/Viridis) to show activation.

**If you are writing a THEORETICAL / OPTIMIZATION Paper:**
*   **Vibe:** Minimalist, Abstract, "Textbook."
*   **Key Elements:** Focus on graph nodes (circles) and manifolds (planes/surfaces).
*   **Color:** Restrained. mostly Grayscale/Black/White with one highlight color (e.g., Gold or Blue). Avoid "cartoony" elements.

Methodology Section: # Verified method brief for PaperBanana
Canvas ratio 16:9, intended for a two-column NeurIPS paper at 7.0 cm width. Use a clean vector editorial style, white background, dark navy text, teal and orange accents, thin gray grid lines, rounded rectangles, no logos, no decorative 3D elements. The figure must show a single integrated development map, not two independent columns.

Place a large left-to-right spine from 2009 to 2026 with five horizontal lanes: storage formats, parallel kernels, compilers, accelerators, and workloads. Place the verified papers as compact cards on the lanes and connect only these technical inheritance arrows: Bell GPU SpMV -> SELL-C-sigma (regular SIMD layout); SELL-C-sigma -> CSR5 (segmented portable tiles); CSR5 -> merge-based GPU SpMV (load-balanced work queues); TACO -> unified iteration transformations -> MLIR sparse dialect -> SparseTIR (composable sparse representation and scheduling); SpArch -> GAMMA -> Flexagon (merge and adaptive sparse-sparse dataflow); DASP -> SMaT -> FlashSparse -> Libra (MMA/Tensor-Core mapping for irregular sparsity); SparseGPT/Wanda -> EC-SpMV -> MACKO (LLM sparsity becomes block/index co-design).

Every paper card must contain only short title, year, and operation. Use readable 7.5 pt equivalent labels, no tiny annotations. Use arrow labels only when necessary, placed midway along the arrow with a small white halo. Keep the lower-right quadrant filled by the 2025-2026 LLM and adaptive GPU work. Avoid arrow crossings by routing arrows within lanes and using gentle elbow connectors. Include a small legend for lane colors and arrow meaning. Do not invent papers, years, affiliations, or performance numbers.
Diagram Caption: Show a verified technical inheritance timeline for sparse matrix computation
Your Output:
