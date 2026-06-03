from graph import graph
from pdf_loader import load_patient_folder
import json

text = load_patient_folder(
    "patients/patient_1"
)

result = graph.invoke(
    {
        "pdf_text": text,
        "trace": []
    }
)

with open(
    "outputs/summary.json",
    "w"
) as f:

    json.dump(
        result["discharge_summary"],
        f,
        indent=2
    )

with open(
    "traces/trace.json",
    "w"
) as f:

    json.dump(
        result["trace"],
        f,
        indent=2
    )