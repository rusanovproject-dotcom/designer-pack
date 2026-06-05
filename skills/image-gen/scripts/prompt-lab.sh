#!/bin/bash
# Prompt Lab — A/B тестирование промтов
# Генерирует 4 варианта одного промта с вариациями через nano-banana-2
# Отправляет все 4 в Telegram для выбора
#
# Использование:
#   ./prompt-lab.sh "base prompt" "variation1" "variation2" "variation3" "variation4"
#
# Пример:
#   ./prompt-lab.sh "marble bust, dark void background #0c0c10" \
#     "blue neon halo ring behind, cinematic" \
#     "blue light from cracks, atmospheric fog" \
#     "levitating above water, reflection" \
#     "portal gateway behind, tiny figure"

set -e

BASE="$1"
OUT_DIR="/tmp/prompt-lab-$(date +%s)"
mkdir -p "$OUT_DIR"

# Загрузить Telegram credentials (опционально — для отправки превью в бота).
# Положи ADMIN_BOT_TOKEN и ADMIN_CHAT_ID в .env, укажи путь через TG_ENV.
[ -n "$TG_ENV" ] && [ -f "$TG_ENV" ] && source "$TG_ENV"

echo "Prompt Lab: generating 4 variants..."
echo "Base prompt: $BASE"
echo "Output: $OUT_DIR"

for i in 2 3 4 5; do
  VAR="${!i}"
  if [ -z "$VAR" ]; then continue; fi

  VARIANT_NUM=$((i - 1))
  FULL_PROMPT="$BASE, $VAR"

  echo ""
  echo "--- Variant $VARIANT_NUM: $VAR ---"

  RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/models/google/nano-banana-2/predictions" \
    -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
    -H "Content-Type: application/json" \
    -H "Prefer: wait" \
    -d "{
      \"input\": {
        \"prompt\": \"$FULL_PROMPT\",
        \"aspect_ratio\": \"16:9\"
      }
    }")

  IMAGE_URL=$(echo "$RESPONSE" | python3 -c "
import sys, json
data = json.loads(sys.stdin.read(), strict=False)
if data.get('status') == 'failed':
    print('ERROR: ' + str(data.get('error', 'unknown')), file=sys.stderr)
    sys.exit(1)
output = data.get('output', '')
if isinstance(output, str): print(output)
elif isinstance(output, dict): print(output.get('url', ''))
elif isinstance(output, list): print(output[0] if output else '')
else: print(output or '')
")

  if [ -z "$IMAGE_URL" ] || [[ "$IMAGE_URL" == ERROR* ]]; then
    echo "FAILED: $IMAGE_URL"
    continue
  fi

  OUTPUT_FILE="$OUT_DIR/variant-${VARIANT_NUM}.jpg"
  curl -s -o "$OUTPUT_FILE" "$IMAGE_URL"

  # Отправить в Telegram
  curl -s -X POST "https://api.telegram.org/bot${ADMIN_BOT_TOKEN}/sendPhoto" \
    -F "chat_id=${ADMIN_CHAT_ID}" \
    -F "photo=@${OUTPUT_FILE}" \
    -F "caption=Prompt Lab | Variant ${VARIANT_NUM}: ${VAR}"

  echo "Variant $VARIANT_NUM: saved to $OUTPUT_FILE, sent to Telegram"
done

echo ""
echo "All variants in: $OUT_DIR"
echo "Review in Telegram and pick the best one."
echo ""
echo "After picking the best, record in memory.md:"
echo "  - Date: $(date +%Y-%m-%d)"
echo "  - Base: $BASE"
echo "  - Winner: Variant N"
echo "  - Why: [reason]"
