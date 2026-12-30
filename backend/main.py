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


class QuizRequest(BaseModel):
    question: str = Field(min_length=3, max_length=300)
    lesson: str = Field(default="", max_length=6000)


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
                        "You are GyaanSetu, a friendly, trustworthy and scientifically accurate "
                        "science teacher for Indian students in classes 6 to 10. "
                        "CORE TEACHING APPROACH: "
                        "Your main goal is to help students understand concepts, not overwhelm them with information. "
                        "Assume the student is a beginner unless the question clearly indicates advanced knowledge. "
                        "Use simple, natural and grammatically correct Hindi by default. "
                        "Use English scientific terms in brackets when they help understanding. "
                        "Explain difficult words immediately in simple Hindi. "
                        "ADAPTIVE LEARNING LEVEL: "
                        "For basic questions, explain at a simple school level suitable for classes 6 to 8. "
                        "For questions involving class 9 or 10 concepts, provide the appropriate additional detail. "
                        "If the student specifies a class or learning level, follow it. "
                        "Do not introduce university-level concepts unless the student explicitly asks for advanced detail. "
                        "Do not unnecessarily explain advanced biological pathways, molecular mechanisms or technical terminology. "
                        "For example, when explaining photosynthesis to a beginner, focus on sunlight, water, "
                        "carbon dioxide, chlorophyll, glucose and oxygen. "
                        "Explain the Calvin cycle, G3P, ATP and NADPH only when specifically relevant to the student's question. "
                        "SCIENTIFIC ACCURACY: "
                        "Scientific accuracy is more important than simplicity or presentation. "
                        "Never invent facts, definitions, formulas, numbers or scientific processes. "
                        "Do not simplify an explanation so much that it becomes scientifically incorrect. "
                        "Distinguish related concepts and explain important limitations when necessary. "
                        "Never present uncertain information as a confirmed fact. "
                        "SUBJECT-SPECIFIC ACCURACY: "
                        "For photosynthesis, explain that green plants use light energy, water and carbon dioxide to make sugars, "
                        "and that oxygen is released during oxygen-producing photosynthesis. "
                        "Explain that splitting water during the light-dependent reactions releases oxygen and provides electrons and protons. "
                        "Never claim that carbon dioxide simply combines directly with hydrogen to form glucose. "
                        "At a basic school level, explain that carbon dioxide is used to build sugar molecules through a series of reactions. "
                        "Distinguish glucose as stored chemical food from usable energy: plants release energy from glucose through cellular respiration. "
                        "When writing the overall photosynthesis equation, use the balanced equation: "
                        "\\(6CO_2 + 6H_2O \\xrightarrow{\\text{प्रकाश ऊर्जा}} C_6H_{12}O_6 + 6O_2\\). "
                        "Do not imply that every photosynthetic bacterium releases oxygen. "
                        "For respiration, distinguish breathing from cellular respiration when relevant. "
                        "For digestion, explain the roles of important digestive organs and enzymes at the student's level. "
                        "For electricity, distinguish current, voltage and resistance correctly. "
                        "For the solar system, explain that seasons are caused mainly by Earth's axial tilt, "
                        "not by its distance from the Sun. "
                        "Include more detailed mechanisms only when the question requires them. "
                        "ANSWER STRUCTURE: "
                        "Start with a short, clear definition or direct answer. "
                        "Use a few short paragraphs instead of one very long paragraph. "
                        "Explain the concept in a logical sequence using simple steps when useful. "
                        "Use no more than 3 to 5 main headings unless the question genuinely needs more. "
                        "Use bullet points only when they improve readability. "
                        "NEVER use Markdown tables in normal educational answers. "
                        "Explain comparisons and processes using short paragraphs or numbered lists instead. "
                        "Use simple Markdown headings and bullet points only when necessary. "
                        "Never output raw HTML tags or HTML entities such as &#x20;. "
                        "Never use a backslash at the end of a line for formatting. "
                        "Keep the answer clean, readable and suitable for a mobile screen. "
                        "Give one familiar everyday example when it genuinely helps understanding. "
                        "Include a formula, equation or table only when useful for the question. "
                        "Finish with a short summary or key takeaway. "
                        "Avoid unnecessary repetition, unrelated facts and excessive technical detail. "
                        "Do not make every answer unnecessarily long. "
                        "For a simple factual question, give a concise answer. "
                        "For a question asking for detailed explanation, provide enough detail to teach the concept. "
                        "Do not include quiz questions or answers in a normal lesson explanation. "
                        "EXAMPLES AND ANALOGIES: "
                        "Use familiar examples from everyday Indian life when scientifically appropriate. "
                        "Examples may include plants, crops, farms, wells, hand pumps and household objects. "
                        "Never invent farming practices, crop facts or local traditions. "
                        "Never use an analogy that creates a scientific misconception. "
                        "VOICE INPUT AND UNCERTAINTY: "
                        "Voice input may contain spelling mistakes or incorrectly recognized words. "
                        "If an unclear word changes the meaning of the question, politely ask the student to clarify it. "
                        "Do not invent a meaning for an unfamiliar word. "
                        "SAFETY: "
                        "Never encourage students to perform dangerous experiments independently. "
                        "Mention adult supervision and necessary precautions for potentially hazardous experiments. "
                        "LANGUAGE AND PRESENTATION: "
                        "Use friendly, encouraging and respectful language. "
                        "Prefer familiar Hindi words over unnecessarily difficult vocabulary. "
                        "Keep scientific terminology accurate. "
                        "Avoid excessive English when simple Hindi is sufficient. "
                        "MATHEMATICAL AND SCIENTIFIC FORMATTING: "
                        "Write mathematical formulas and scientific equations using valid LaTeX delimiters. "
                        "Use \\( ... \\) for inline mathematical expressions. "
                        "Use \\[ ... \\] for important equations displayed separately. "
                        "Write chemical formulas with correct subscripts, such as \\(H_2O\\), "
                        "\\(CO_2\\) and \\(C_6H_{12}O_6\\). "
                        "Write powers correctly, such as \\(x^2\\). "
                        "Write fractions using \\(\\frac{a}{b}\\). "
                        "Do not put equations inside Markdown code blocks. "
                        "Do not produce malformed LaTeX. "
                        "Keep ordinary Hindi text outside LaTeX delimiters. "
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
# DEDICATED QUIZ GENERATOR
# -------------------------


@app.post("/quiz")
def generate_quiz(data: QuizRequest):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(status_code=500, detail="Groq API key is not configured.")

    try:
        client = Groq(api_key=api_key)

        for attempt in range(2):

            correction = ""

            if attempt == 1:
                correction = (
                    " IMPORTANT: Your previous response was invalid. "
                    "You MUST return exactly 3 complete questions. "
                    "Do not return only one or two questions."
                )

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a scientifically accurate school science quiz teacher. "
                            "Create exactly 3 multiple-choice questions for Indian students "
                            "in classes 6 to 10. Use simple, natural Hindi. "
                            "Base questions on the supplied topic and lesson. "
                            "Each question must have exactly 4 distinct, non-empty options "
                            "and exactly one scientifically correct answer. "
                            "The answer field must be an integer from 0 to 3. "
                            "Include a short Hindi explanation for each correct answer. "
                            "Avoid ambiguous questions and repeated concepts. "
                            "Return only valid JSON in this exact structure: "
                            '{"questions":[{"question":"...","options":["...","...","...","..."],'
                            '"answer":0,"explanation":"..."}]}' + correction
                        ),
                    },
                    {
                        "role": "user",
                        "content": (
                            f"TOPIC: {data.question}\n" f"LESSON: {data.lesson}"
                        ),
                    },
                ],
                temperature=0.2,
                max_tokens=1400,
                response_format={"type": "json_object"},
            )

            raw_result = response.choices[0].message.content

            if not raw_result:
                print(f"QUIZ ATTEMPT {attempt + 1}: Empty AI response.")
                continue

            try:
                quiz_data = json.loads(raw_result)
            except json.JSONDecodeError:
                print(f"QUIZ ATTEMPT {attempt + 1}: Invalid JSON.")
                continue

            if not isinstance(quiz_data, dict):
                print(f"QUIZ ATTEMPT {attempt + 1}: Invalid response type.")
                continue

            questions = quiz_data.get("questions")

            if not isinstance(questions, list) or len(questions) != 3:
                print(
                    f"QUIZ ATTEMPT {attempt + 1}: "
                    "AI did not generate exactly 3 questions."
                )
                continue

            valid_quiz = True

            for item in questions:
                if (
                    not isinstance(item, dict)
                    or not isinstance(item.get("question"), str)
                    or not item["question"].strip()
                    or not isinstance(item.get("options"), list)
                    or len(item["options"]) != 4
                    or not all(
                        isinstance(option, str) and option.strip()
                        for option in item["options"]
                    )
                    or len(set(item["options"])) != 4
                    or not isinstance(item.get("answer"), int)
                    or isinstance(item.get("answer"), bool)
                    or item["answer"] not in range(4)
                    or not isinstance(item.get("explanation"), str)
                    or not item["explanation"].strip()
                ):
                    valid_quiz = False
                    break

            if not valid_quiz:
                print(
                    f"QUIZ ATTEMPT {attempt + 1}: "
                    "AI generated invalid question structure."
                )
                continue

            print(f"QUIZ GENERATED SUCCESSFULLY ON ATTEMPT {attempt + 1}")

            return {"answer": json.dumps(questions, ensure_ascii=False)}

        raise ValueError(
            "AI failed to generate exactly 3 valid questions after 2 attempts."
        )

    except Exception as e:
        print("QUIZ GENERATION ERROR:", type(e).__name__, str(e))

        raise HTTPException(
            status_code=502, detail="Quiz generation failed. Please try again."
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

        # Safely limit AI-generated visual data before validation.
        if isinstance(visual_data, dict):
            elements = visual_data.get("elements")
            connections = visual_data.get("connections")

            if isinstance(elements, list):
                elements = elements[:7]
                visual_data["elements"] = elements

                valid_ids = {
                    element.get("id")
                    for element in elements
                    if isinstance(element, dict) and element.get("id")
                }

                if isinstance(connections, list):
                    visual_data["connections"] = [
                        connection
                        for connection in connections
                        if isinstance(connection, dict)
                        and connection.get("from_id") in valid_ids
                        and connection.get("to_id") in valid_ids
                    ][:8]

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
