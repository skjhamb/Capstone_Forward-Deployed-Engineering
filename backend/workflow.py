from agents.phi_guard import mask_phi

from agents.completeness import check_completeness

from agents.followup import generate_questions

from agents.routing import route_case

from backend.llm_service import get_recommendation

from backend.llm_service import get_recommendation

def process_case(case):

    masked_case, token_map = mask_phi(case)

    missing = check_completeness(masked_case)

    if missing:

        return {
            "status": "PEND",
            "missing": missing,
            "questions":
                generate_questions(missing)
        }

    route = route_case(masked_case)

    recommendation = get_recommendation(
        masked_case
    )

    return {

        "route": route,

        "ai_recommendation":
        recommendation,

        "final_status":
        "AWAITING_HUMAN_REVIEW"
    }
