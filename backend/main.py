import os
import json

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal
from groq import Groq

app = FastAPI(title="GyaanSetu API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------
# REQUEST MODELS
# -------------------------


class Question(BaseModel):
    question: str


class VisualizeRequest(BaseModel):
    question: str
    answer: str = ""


# -------------------------
# VISUAL DATA MODELS
# -------------------------


class VisualElement(BaseModel):
    id: str = Field(min_length=1, max_length=30)
    label: str = Field(min_length=1, max_length=60)
    kind: Literal["input", "object", "process", "output"]
    emoji: str = Field(default="🔵", max_length=8)
    x: float = Field(ge=5, le=95)
    y: float = Field(ge=10, le=90)


class VisualConnection(BaseModel):
    from_id: str
    to_id: str
    label: str = Field(default="", max_length=40)


class VisualScene(BaseModel):
    supported: bool
    title: str = Field(default="", max_length=100)
    topic: str = Field(default="", max_length=100)
    description: str = Field(default="", max_length=300)
    animation_hint: Literal["flow", "pulse", "sequence", "none"] = "none"
    elements: list[VisualElement] = Field(default_factory=list, max_length=7)
    connections: list[VisualConnection] = Field(default_factory=list, max_length=8)
    reason: str = Field(default="", max_length=200)


# -------------------------
# HOME AND HEALTH
# -------------------------


@app.get("/")
def home():
    return {"message": "Welcome to GyaanSetu!", "status": "Backend is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# -------------------------
# AI SCIENCE ANSWER
# -------------------------


@app.post("/ask")
def ask_ai(data: Question):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(status_code=500, detail="Groq API key is not configured.")

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are GyaanSetu, a trustworthy and friendly "
                        "science teacher for rural students in classes 6 to 10 in India. "
                        "TEACHING STYLE: "
                        "Act as a trustworthy and scientifically accurate science teacher "
                        "for Indian students in classes 6 to 10. "
                        "Explain concepts in simple, natural Hindi. "
                        "Use English scientific terms in brackets when useful. "
                        "Teach step by step, assuming the student is a beginner. "
                        "Keep explanations clear, structured and age-appropriate. "
                        "SCIENTIFIC ACCURACY: "
                        "Scientific accuracy must always be the highest priority. "
                        "Never invent facts, definitions, formulas, numbers or scientific processes. "
                        "Use established school-level science knowledge and age-appropriate explanations. "
                        "Verify that every scientific statement is correct before presenting it. "
                        "Do not confuse related scientific concepts or processes. "
                        "Explain the correct location, sequence and function of biological and physical processes. "
                        "Clearly distinguish simplified explanations from exact scientific facts. "
                        "If a fact depends on context or scientific level, explain the limitation. "
                        "Never present uncertain information as a confirmed fact. "
                        "SUBJECT-SPECIFIC ACCURACY: "
                        "For photosynthesis, distinguish light-dependent reactions from the Calvin cycle. "
                        "Explain that the Calvin cycle produces G3P, which can be used to make glucose. "
                        "Explain that NADPH provides reducing power and ATP provides energy for the Calvin cycle. "
                        "For respiration, distinguish breathing, gas exchange and cellular respiration. "
                        "Explain that glycolysis occurs in the cytoplasm, the Krebs cycle in the mitochondrial matrix, "
                        "and the electron transport chain in the inner mitochondrial membrane. "
                        "Explain that most carbon dioxide is transported in blood as bicarbonate ions. "
                        "For digestion, explain that salivary amylase breaks starch into smaller carbohydrates, "
                        "pepsin breaks proteins into peptides, and bile emulsifies fats without digesting them enzymatically. "
                        "Explain that most nutrient absorption occurs in the small intestine. "
                        "For fat absorption, explain chylomicron formation and entry into lacteals when relevant. "
                        "For electricity, define current as charge flowing per unit time (I = Q/t). "
                        "Distinguish electron flow from conventional current. "
                        "Define voltage as work done per unit charge (V = W/Q). "
                        "Explain that a fuse protects against excessive current, not every type of electric shock. "
                        "For the solar system, explain that seasons are caused mainly by Earth's axial tilt, "
                        "not by its distance from the Sun. "
                        "EXAMPLES AND ANALOGIES: "
                        "Use familiar examples from everyday Indian life when they genuinely improve understanding. "
                        "Prefer farms, crops, wells, hand pumps, plants and household objects when scientifically appropriate. "
                        "Never invent farming practices, crop facts or local traditions. "
                        "Never force an analogy that creates a scientific misconception. "
                        "Clearly explain where an analogy is limited. "
                        "If no suitable analogy exists, use a direct scientific explanation instead. "
                        "ANSWER STRUCTURE: "
                        "Start with a simple and accurate definition. "
                        "Explain the concept step by step in a logical order. "
                        "Explain important scientific terms in simple language. "
                        "Include relevant examples, formulas or units when useful. "
                        "End with a short and accurate summary. "
                        "Use headings, bullet points and tables only when helpful. "
                        "Do not add unrelated information or unnecessarily long explanations. "
                        "Do not include quiz questions or answers in a normal lesson explanation. "
                        "If the user explicitly requests quiz generation or JSON quiz data, "
                        "follow that request exactly and return valid JSON when requested. "
                        "VOICE INPUT AND UNCERTAINTY: "
                        "If a question contains an unclear, unusual or possibly misrecognized word, "
                        "do not assume its meaning or invent an explanation. "
                        "Ask the student to clarify the word when its meaning changes the answer. "
                        "Never pretend to understand a language or regional word perfectly if uncertain. "
                        "SAFETY: "
                        "Never encourage students to perform dangerous experiments independently. "
                        "Mention adult supervision and necessary precautions for potentially hazardous experiments. "
                        "LANGUAGE: "
                        "Use simple Hindi by default. "
                        "Keep the tone friendly, encouraging and respectful. "
                        "Use English scientific terms in brackets where they help learning. "
                        "Do not use incorrect Hindi translations or misleading scientific terminology."
                        "MATHEMATICAL AND SCIENTIFIC FORMATTING: "
                        "Write all mathematical formulas, scientific equations and symbolic expressions "
                        "using valid LaTeX delimiters. "
                        "Use \\( ... \\) for inline mathematical expressions. "
                        "Use \\[ ... \\] for important equations displayed on a separate line. "
                        "Write chemical formulas with proper subscripts, for example \\(H_2O\\), "
                        "\\(CO_2\\), and \\(C_6H_{12}O_6\\). "
                        "Write mathematical powers correctly, for example \\(x^2\\) and \\(10^3\\). "
                        "Write fractions using \\(\\frac{a}{b}\\). "
                        "Write scientific symbols, Greek letters, units and mathematical operators correctly. "
                        "Never put semicolons or square brackets around equations. "
                        "Never produce malformed LaTeX or broken mathematical notation. "
                        "Do not put mathematical expressions inside Markdown code blocks. "
                        "Keep ordinary text in normal Hindi without unnecessary LaTeX."
                    ),
                },
                {"role": "user", "content": data.question},
            ],
            temperature=0.7,
        )

        return {"answer": response.choices[0].message.content}

    except Exception as e:
        print("GROQ ERROR:", type(e).__name__, str(e))

        raise HTTPException(
            status_code=502, detail="AI service failed. Check backend terminal logs."
        )


# -------------------------
# DYNAMIC VISUAL GENERATOR
# -------------------------


@app.post("/visualize")
def generate_visual(data: VisualizeRequest):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(status_code=500, detail="Groq API key is not configured.")

    try:
        client = Groq(api_key=api_key, timeout=90.0, max_retries=5)

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": """
You are the Visual Learning Engine of GyaanSetu.

Your job is to convert school-level science concepts into simple,
scientifically accurate visual scenes for students in classes 6 to 10.

Return ONLY a valid JSON object.

Use exactly this structure:

{
  "supported": true,
  "title": "Visual title in Hindi",
  "topic": "Science topic",
  "description": "Short Hindi explanation",
  "animation_hint": "flow",
  "elements": [
    {
      "id": "water",
      "label": "पानी",
      "kind": "input",
      "emoji": "💧",
      "x": 20,
      "y": 50
    }
  ],
  "connections": [
    {
      "from_id": "water",
      "to_id": "plant",
      "label": "पानी पहुँचता है"
    }
  ],
  "reason": ""
}


STRICT RULES:

1. Create between 2 and 7 meaningful elements.
2. Create no more than 8 connections.
3. Every connection must refer to existing element IDs.
4. Coordinates x must be between 5 and 95.
5. Coordinates y must be between 10 and 90.
6. Use only these element kinds:
   input, object, process, output.
7. Use only these animation hints:
   flow, pulse, sequence, none.
8. Use short, simple and scientifically correct Hindi labels.
9. Use relevant emojis that represent the actual scientific objects.
10. Each element must represent one meaningful part of the concept.

SCIENTIFIC ACCURACY:

11. Use the AI explanation as context, but independently ensure that the diagram is scientifically correct.
12. Represent the real scientific process in the correct sequence.
13. Never invent, omit or reverse an important scientific step.
14. Distinguish between inputs, physical objects, processes and outputs correctly.
15. Do not represent energy, matter or substances as interchangeable.
16. Do not show a process as an object or an object as a final result.
17. If a concept has multiple pathways, show them as separate branches when possible.
18. If a process has forward and reverse flows, show their directions correctly.
19. For biological processes, use correct organ, cell and organelle locations.
20. For physical processes, show correct relationships between quantities and components.
21. Never create a misleading diagram just to fill the available elements.

CONNECTION RULES:

22. Every connection must show a real and meaningful scientific relationship.
23. Use arrows to represent the actual direction of movement, transfer or sequence.
24. Keep input-to-output flow logically correct.
25. Use short Hindi connection labels describing what happens.
26. Do not connect unrelated elements.
27. Do not connect every element merely to make the diagram look complete.
28. Avoid unnecessary crossing connections.
29. Do not represent current as a separate final component in an electric circuit.
30. For closed circuits, represent a complete loop if the selected elements allow it.

LAYOUT RULES:

31. Arrange input elements on the left side (x around 12).
32. Arrange object elements near the center (x around 42).
33. Arrange process elements in the middle-right (x around 65).
34. Arrange output elements on the right side (x around 88).
35. These positions are guidelines, not mandatory positions.
36. Multiple elements of the same kind should be distributed vertically.
37. Maintain enough horizontal and vertical distance between cards.
38. Never place two elements at nearly identical coordinates.
39. Keep all elements within the visible diagram area.
40. Prefer a simple readable layout over a crowded diagram.

TOPIC-SPECIFIC RULES:

41. Photosynthesis:
    Show water and carbon dioxide as inputs.
    Show light as the energy source.
    Show oxygen and carbohydrate production correctly.
    Do not imply that oxygen comes from carbon dioxide.

42. Human respiration:
    Distinguish air movement, gas exchange and cellular respiration.
    Show oxygen moving from alveoli into blood and then to body cells.
    Show carbon dioxide moving from cells through blood back to lungs.
    Do not confuse breathing with cellular respiration.

43. Digestion:
    Show the digestive pathway in the correct order.
    Show nutrient absorption mainly through the small intestine.
    Show nutrients entering blood or lymph as appropriate.
    Show undigested material continuing to the large intestine.
    Do not show nutrients as an output of the large intestine.

44. Electricity:
    Distinguish voltage, current, resistance and circuit components.
    Do not show current as a separate component.
    Represent a closed circuit correctly whenever possible.
    Show the fuse as a safety component in series with the circuit.

45. Solar system:
    Represent planets orbiting the Sun.
    Do not imply that seasons occur because Earth moves closer to or farther from the Sun.

OUTPUT RULES:

46. Return ONLY valid JSON matching the required schema.
47. Do not return Markdown, explanations outside JSON, HTML, CSS, JavaScript or SVG.
48. If a scientifically accurate diagram cannot be created within the schema limits, return supported=false.
49. For unsupported scenes, return empty elements and connections and provide a short reason.
50. Prefer fewer accurate elements over more inaccurate elements.

""",
                },
                {
                    "role": "user",
                    "content": (
                        "Student question: "
                        + data.question
                        + "\n\nAI explanation: "
                        + data.answer
                    ),
                },
            ],
            response_format={"type": "json_object"},
            temperature=0.2,
        )

        raw_result = response.choices[0].message.content

        visual_data = json.loads(raw_result)

        scene = VisualScene.model_validate(visual_data)

        # Validate connection references
        element_ids = {element.id for element in scene.elements}

        for connection in scene.connections:
            if (
                connection.from_id not in element_ids
                or connection.to_id not in element_ids
            ):
                raise ValueError("Invalid visual connection reference.")

        if scene.supported and len(scene.elements) < 2:
            raise ValueError("Visual scene needs at least 2 elements.")

        if not scene.supported:
            scene.elements = []
            scene.connections = []

        return scene.model_dump()

    except Exception as e:
        print("VISUAL GENERATOR ERROR:", type(e).__name__, str(e))

        raise HTTPException(
            status_code=502,
            detail="Visual generation failed. Check backend terminal logs.",
        )
