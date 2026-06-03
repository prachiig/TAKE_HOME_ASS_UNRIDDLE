from typing import TypedDict

class AgentState(TypedDict):

    pdf_text: str

    extracted_data: dict

    med_changes: dict

    conflicts: list

    pending_results: list

    discharge_summary: dict

    trace: list