{{- define "chat-bot.name" -}}
node-express-app
{{- end }}

{{- define "chat-bot.labels" -}}
app.kubernetes.io/name: {{ include "chat-bot.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}
