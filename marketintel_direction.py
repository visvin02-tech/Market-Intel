"""Platform-wide MarketIntel decision contract. Fails closed on unverified evidence."""
from typing import Any
VALID_DIRECTIONS={"BUY","SELL","HOLD","WATCH","AVOID","APPLY","NO APPLY","REDUCE","EXIT","ROTATE","ACCUMULATE","NO ACTION","NO RECOMMENDATION","RISK ALERT","OPPORTUNITY","MONITOR"}
def build_direction(*,domain:str,subject:str,verified:bool,critical_gaps:list[str]|None=None,source_references:list[str]|None=None,insight:str="",direction:str="NO RECOMMENDATION",action_now:str="",rationale:str="",risk_controls:list[str]|None=None,invalidation:str="",horizon:str="",confidence:str="UNRATED",internal_tasks:list[dict[str,Any]]|None=None)->dict[str,Any]:
 gaps=list(critical_gaps or []); refs=list(source_references or []); direction=str(direction or "NO RECOMMENDATION").strip().upper()
 if direction not in VALID_DIRECTIONS: direction="NO RECOMMENDATION"
 blocked=not verified or bool(gaps) or not refs
 if blocked:
  direction="NO RECOMMENDATION"; action="No actionable trade, investment, application, or portfolio change is recommended from this assessment."; status="BLOCKED — MarketIntel internal verification KRA open"; conf="NOT RATED — VERIFICATION INCOMPLETE"
 else:
  action=action_now.strip() or "Follow the stated direction and risk controls."; status="CLOSED — DIRECTION ISSUED"; conf=confidence
 return {"domain":domain.strip().upper(),"subject":subject,"direction":direction,"insight":insight.strip() or "No verified insight available.","action_now":action,"rationale":rationale.strip(),"horizon":horizon,"risk_controls":list(risk_controls or []),"invalidation":invalidation.strip() or "Reassess when material verified evidence changes.","confidence":conf,"source_references":refs,"client_validation_request":None,"internal_status":status,"internal_research_tasks":list(internal_tasks or [])+[{"task":g,"owner":"MarketIntel Research","status":"OPEN"} for g in gaps],"closure_rule":"MarketIntel owns evidence gathering, cross-checking, analysis, and closure; never delegate verification to the end user."}
