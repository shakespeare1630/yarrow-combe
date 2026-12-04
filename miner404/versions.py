"""The plan the miner runs. At the full per-prompt limit it is the standard plan below; below that limit the
reduced-budget plan replaces it (budget.LOW_BUDGET, the switch described in budget.py)."""
from .budget import CREDIT_LIMIT, LOW_BUDGET
from .pipeline import Draft, StagePlan, Step

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'max'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)

if LOW_BUDGET:  # below the full limit: the reduced-budget plan
    SOL = 'gpt-6.1-sol'
    X, H, M = (SOL, 'xhigh'), (SOL, 'high'), (SOL, 'max')
    DETAIL = (' Before anything else, compare the reference photo with the current model for small visible details that the '
              'model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, '
              'proportions, pose and colours as they are.')  # the detail line of rounds 6-13, as in the standard plan
    STARTS = ('plain', 'proportions', 'plain', 'proportions', 'plain', 'proportions')  # the standard plan's draft order
    N_DRAFTS = 6 if CREDIT_LIMIT >= 3_750_000 else 4 if CREDIT_LIMIT >= 3_250_000 else 3
    ACTIVE_PLAN = StagePlan(
        drafts=tuple(Draft(start=start, model=SOL, effort='high') for start in STARTS[:N_DRAFTS]),
        steps=(
            Step(rewrites=(X,), focus=('materials', 'shape'), fallback=H, info=('gate',)),             # round 1
            Step(rewrites=(X,), focus=('materials', 'shape'), fallback=H, info=('gate',)),             # round 2
            Step(rewrites=(X,), fallback=H, info=('gate',)),                                           # round 3
            Step(rewrites=(X,), fallback=H, info=('gate',)),                                           # round 4
            Step(rewrites=(X,), fallback=H, info=('gate',)),                                           # round 5
            Step(rewrites=(M,), fallback=X, info=('gate',), nudge=DETAIL),                             # round 6 (planner may set xhigh)
            Step(rewrites=(X,), fallback=H, info=('gate',), nudge=DETAIL),                             # round 7
            Step(rewrites=(X,), fallback=H, info=('gate',), nudge=DETAIL),                             # round 8
            Step(rewrites=(X,), fallback=H, info=('gate',), nudge=DETAIL),                             # round 9
            Step(rewrites=(H,), info=('gate',), nudge=DETAIL, optional=True),                          # round 10, if budget remains
            Step(rewrites=(H,), info=('gate',), nudge=DETAIL, optional=True),                          # round 11, if budget remains
            Step(rewrites=(H,), patch=True, info=('gate',), nudge=DETAIL, optional=True),              # round 12, patch edit
            Step(rewrites=(H,), patch=True, info=('gate',), nudge=DETAIL, optional=True),              # round 13, patch edit
        ),
        draft_keep=1,
        fill=0.999,
        render_cap=76,
        keep_dark=True,
        lazy_select=True,
    )


# rounds 3 and 5: a short guide to which differences from the photo matter most
from dataclasses import replace as _replace
from .prompts import PLAYBOOK as _PLAYBOOK
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_replace(step, nudge=step.nudge + _PLAYBOOK) if index in (2, 4) else step
                                               for index, step in enumerate(ACTIVE_PLAN.steps)))
