@echo off
rem AI Radar - weekly radar scan (writes out\week_radar.log)
cd /d "C:\Users\Bots\Documents\AI Radar"
if not exist out mkdir out
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
echo === gh_radar: ai agents === > "out\week_radar.log"
py ops\gh_radar.py "ai agents" --days 7 --min-stars 100 --limit 30 >> "out\week_radar.log" 2>&1
echo === gh_radar: llm === >> "out\week_radar.log" 2>&1
py ops\gh_radar.py "llm" --days 7 --min-stars 100 --limit 30 >> "out\week_radar.log" 2>&1
echo === gh_radar: mcp === >> "out\week_radar.log" 2>&1
py ops\gh_radar.py "mcp" --days 14 --min-stars 100 --limit 30 >> "out\week_radar.log" 2>&1
echo === ALL_DONE === >> "out\week_radar.log" 2>&1
