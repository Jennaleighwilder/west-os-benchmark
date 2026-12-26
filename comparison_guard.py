"""Evidence qualification for synthetic simulation outcomes; no deployment policy."""
import math
def qualify(candidate, baseline, metrics=("cascade_failures","total_harm","false_positives","ticks_unstable")):
    """Only claim non-worsening if all specified lower-is-better metrics qualify."""
    if not metrics or len(set(metrics))!=len(metrics):
        raise ValueError("unique metrics required")
    try:
        for k in metrics:
            for x in (candidate[k],baseline[k]):
                if type(x) not in (int,float) or not math.isfinite(x) or x<0:
                    return {"status":"unresolved","deltas":{}}
        d={k:candidate[k]-baseline[k] for k in metrics}
    except (KeyError,TypeError,ValueError):
        return {"status":"unresolved","deltas":{}}
    return {"status":"nonworsening_improvement" if all(x<=0 for x in d.values()) and any(x<0 for x in d.values()) else "tradeoff_or_no_improvement","deltas":d}
