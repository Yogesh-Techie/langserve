{{- define "ollama.name" -}}
ollama
{{- end }}

{{- define "ollama.fullname" -}}
{{ .Release.Name }}-ollama
{{- end }}
