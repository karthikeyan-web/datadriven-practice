SELECT
  COUNT(DISTINCT sender_id) AS conversation_count,
  COUNT(distinct reply_to) AS replying_users
FROM chat_msgs
WHERE sender_id IS NOT NULL
  AND reply_to IS NOT NULL
