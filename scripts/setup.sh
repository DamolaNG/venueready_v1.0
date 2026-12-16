#!/bin/bash
# Sets up everything for the course on a Mac. Run it as often as you like: finished steps are skipped.
#
#   cd ~/Documents/ai-engineering-8wk/venueready_v1.0 && ./scripts/setup.sh

set -u

PROJECT="$(cd "$(dirname "$0")/.." && pwd)"
COURSE="$(dirname "$PROJECT")"
ENVIRONMENT="$COURSE/.venv"
PYTHON="$ENVIRONMENT/bin/python"
LESSONS="$COURSE/ai-engineering-from-scratch"
GPT_BOOK="$COURSE/LLMs-from-scratch"

heading() { printf '\n[%s] %s\n' "$1" "$2"; }
good()    { printf '  ok: %s\n' "$1"; }
stop() {
  printf '\n  PROBLEM: %s\n  DO THIS: %s\n' "$1" "$2"
  printf '  If that does not help, send Claude everything printed above.\n'
  exit 1
}
has() { command -v "$1" >/dev/null 2>&1; }
ollama_answers() { curl -fsS --max-time 3 http://localhost:11434/api/tags >/dev/null 2>&1; }
find_brew() {
  local brew_path
  for brew_path in /opt/homebrew/bin/brew /usr/local/bin/brew; do
    if [ -x "$brew_path" ]; then eval "$("$brew_path" shellenv)"; return; fi
  done
}
brew_tool() {  # brew_tool <name> <what it is for>
  if has "$1"; then good "$1 is here, for $2"; return; fi
  echo "  Installing $1, for $2"
  brew install "$1" || stop "Homebrew could not install $1." "Check your internet connection and run this script again."
}

[ "$(uname -s)" = Darwin ] || stop "This script only works on a Mac." "In GitHub Codespaces, run: pip install -e '.[dev]'"
echo "Getting your Mac ready. A first run can take up to an hour. If the tools are already here, it takes minutes."

heading 1/8 "Apple's developer tools, which include git and make"
if ! xcode-select -p >/dev/null 2>&1; then
  xcode-select --install
  stop "Apple's installer just opened in its own window." "Click Install, wait until it finishes, then run this script again."
fi
good "installed"

heading 2/8 "Homebrew, which installs other tools for us"
find_brew
if ! has brew; then
  echo "  Type your Mac password if asked. You won't see it appear as you type. That is normal."
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)" \
    || stop "Homebrew did not install." "Check your internet connection and password, then run this script again."
  find_brew
fi
has brew || stop "Terminal can't find Homebrew yet." "Quit Terminal with Cmd+Q, open it and run this script again."
good "ready"

heading 3/8 "Our three command-line tools"
brew_tool uv "managing Python"
brew_tool gh "using GitHub from Terminal"
brew_tool ollama "running AI models on this Mac"

heading 4/8 "The shared Python environment, our private box of Python packages"
for folder in "$LESSONS" "$GPT_BOOK"; do
  [ -f "$folder/requirements.txt" ] || stop "A course folder is missing: $folder" "Ask Claude to put it back."
done
if [ ! -e "$ENVIRONMENT" ]; then
  uv venv --python 3.12 "$ENVIRONMENT" || stop "Python 3.12 did not install." "Check your internet connection and run this script again."
fi
"$PYTHON" -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12))' 2>/dev/null \
  || stop "The environment is damaged or uses another Python version." "Run: mv '$ENVIRONMENT' '$ENVIRONMENT-old' and then run this script again."
echo "  Installing packages for this project and both courses"
uv pip install --python "$PYTHON" -e "${PROJECT}[dev]" -r "$LESSONS/requirements.txt" -r "$GPT_BOOK/requirements.txt" \
  || stop "Some Python packages did not install." "Check your internet connection and run this script again."
# macOS can mark the link to our own code as hidden, and Python ignores hidden links. Unhide it.
chflags nohidden "$ENVIRONMENT"/lib/python3.12/site-packages/*.pth \
  || stop "Python's link to our code is hidden." "Send Claude this message."
good "packages installed"

heading 5/8 "Ollama, the program that runs the AI models"
if ! ollama_answers; then
  if [ -d /Applications/Ollama.app ]; then open -a Ollama; else brew services start ollama; fi
  tries=0
  until ollama_answers || [ "$tries" -ge 30 ]; do sleep 1; tries=$((tries + 1)); done
fi
ollama_answers || stop "Ollama did not start." "Open the Ollama app, or run: brew services start ollama. Then run this script again."
good "running"

heading 6/8 "Three AI models, about 7 GB the first time"
for model in llama3.2:3b qwen2.5:7b nomic-embed-text; do
  if ollama show "$model" >/dev/null 2>&1; then good "$model is here"; continue; fi
  ollama pull "$model" || stop "$model did not download." "Run this script again. It continues from where it stopped."
done

heading 7/8 "GPT-2 weights, about 500 MB, for Sprint 4"
(cd "$GPT_BOOK/ch05/01_main-chapter-code" \
  && "$PYTHON" -c "from gpt_download import download_and_load_gpt2 as get; get('124M', 'gpt2')") \
  || stop "The GPT-2 weights did not download." "Check your internet connection and run this script again."
good "ready"

heading 8/8 "Official Martyn's Law documents from GOV.UK"
while IFS='|' read -r name address; do
  name="$(echo "$name" | xargs)"; address="$(echo "$address" | xargs)"
  case "$name" in ''|'#'*) continue ;; esac
  file="$PROJECT/data/raw/$name"
  if [ -s "$file" ]; then good "$name is here"; continue; fi
  if curl -fsSL --retry 2 -o "$file.part" "$address" && [ "$(head -c 4 "$file.part")" = "%PDF" ]; then
    mv "$file.part" "$file"; good "$name downloaded"
  else
    rm -f "$file.part"
    stop "$name did not download properly." "Wait a minute and run this script again. GOV.UK sometimes refuses downloads for a short time."
  fi
done < "$PROJECT/scripts/sources.txt"

printf '\nFinal check\n'
"$PYTHON" "$PROJECT/scripts/check_setup.py" || stop "One check did not pass." "Follow the line that starts with 'fix', then run this script again."
printf '\nNext: quit Terminal with Cmd+Q, open it again, and switch on Python with:\n  source %s/bin/activate\n' "$ENVIRONMENT"
