@echo off
rem AI Radar - weekly safety pre-checks (writes out\safety_*.txt)
cd /d "C:\Users\Bots\Documents\AI Radar"
if not exist out mkdir out
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
py ops\gh_safety_check.py stablyai/orca > "out\safety_stablyai_orca.txt" 2>&1
py ops\gh_safety_check.py BitterSecurity/Decepticon > "out\safety_bittersecurity_decepticon.txt" 2>&1
py ops\gh_safety_check.py mattpocock/skills > "out\safety_mattpocock_skills.txt" 2>&1
py ops\gh_safety_check.py mksglu/context-mode > "out\safety_mksglu_context-mode.txt" 2>&1
py ops\gh_safety_check.py magnitudedev/magnitude > "out\safety_magnitudedev_magnitude.txt" 2>&1
py ops\gh_safety_check.py shanraisshan/claude-code-best-practice > "out\safety_shanraisshan_claude-code-best-practice.txt" 2>&1
py ops\gh_safety_check.py NousResearch/hermes-agent > "out\safety_nousresearch_hermes-agent.txt" 2>&1
py ops\gh_safety_check.py openai/plugins > "out\safety_openai_plugins.txt" 2>&1
echo === SAFETY_DONE === > "out\safety_done.txt" 2>&1
