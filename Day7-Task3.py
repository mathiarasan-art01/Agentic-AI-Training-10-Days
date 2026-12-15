from sentence_transformers import SentenceTransformer,util
model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    local_files_only=True
)
notes = ["Agentic AI is a type of Artificial Intelligence that can understand goals, make decisions, and perform tasks automatically with minimal human intervention",
"Agentic AI tools to perform complex tasks autonomously.",
"Agentic AI acts like a smart digital assistant"
]
question = " What is Agentic AI?"

note_vectors =model.encode(notes)

question_vector = model.encode(question)

scores = util.cos_sim(question_vector,note_vectors)[0]

for note,score in zip (notes,scores) :
    print(f"score : {score:.2f} -> {note}")
