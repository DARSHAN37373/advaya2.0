# Baseline (normal routine)
BASELINE = {
    "7AM": "active",
    "1PM": "active"
}
def analyze_data(data):
    inactive_hours = data.get("inactive_hours", 0)
    meal_taken = data.get("meal_taken", True)

    risk_score = 0

    if inactive_hours > 3:
        risk_score += 50
    if not meal_taken:
        risk_score += 50

    if risk_score > 70:
        status = "High Risk"
    elif risk_score > 30:
        status = "Moderate Risk"
    else:
        status = "Normal"

    return {
        "status": status,
        "risk_score": risk_score
    }
def analyze_behavior(current):
    """Comprehensive behavior analysis with improved scoring"""
    risk_score = 0
    issues = []
    
    # 1. Behavior deviation from baseline
    morning_activity = current.get("7AM", "unknown")
    if morning_activity != BASELINE["7AM"]:
        risk_score += 40
        issues.append("Morning routine deviation")
    
    # 2. Long inactivity
    inactive_hours = current.get("inactive_hours", 0)
    if inactive_hours > 2:
        risk_score += 40
        issues.append(f"Extended inactivity ({inactive_hours}h)")
    
    # 3. Meal skipped
    meal_taken = current.get("meal_taken", True)
    if not meal_taken:
        risk_score += 20
        issues.append("Meal skipped")
    
    # 4. Missed routine check
    if "7AM" not in current:
        risk_score += 30
        issues.append("Morning routine not reported")
    
    # 5. Combined high-risk condition
    if morning_activity == "inactive" and not meal_taken:
        risk_score += 30
        issues.append("Critical: Inactive + No meal")
    
    # 6. Additional factors
    if inactive_hours > 6:
        risk_score += 20
        issues.append("Extreme inactivity")
    
    # Determine status and recommendations
    if risk_score >= 70:
        status = "HIGH RISK"
        message = "🚨 IMMEDIATE ATTENTION REQUIRED"
        recommendation = "Call emergency services or contact caregiver immediately"
    elif risk_score >= 30:
        status = "WARNING"
        message = "⚠️ Monitor closely"
        recommendation = "Check in within 1 hour"
    else:
        status = "NORMAL"
        message = "✅ All good"
        recommendation = "Continue normal monitoring"
    
    return {
        "status": status,
        "score": risk_score,
        "message": message,
        "recommendation": recommendation,
        "issues": issues,
        "timestamp": datetime.now().isoformat(),
        "data": current
    }