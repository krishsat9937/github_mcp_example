# Summary for krishsat9937/voice_chatbot



---

**Repository Structure for `krishsat9937/voice_chatbot`:**

```markdown
- [README.md](https://github.com/krishsat9937/voice_chatbot/blob/main/README.md)
- [docker-compose.yml](https://github.com/krishsat9937/voice_chatbot/blob/main/docker-compose.yml)
- [install.sh](https://github.com/krishsat9937/voice_chatbot/blob/main/install.sh)
- [start-all.sh](https://github.com/krishsat9937/voice_chatbot/blob/main/start-all.sh)
- [voicemedi.service](https://github.com/krishsat9937/voice_chatbot/blob/main/voicemedi.service)
- **backend**
  - [Dockerfile](https://github.com/krishsat9937/voice_chatbot/blob/main/backend/Dockerfile)
  - [main.py](https://github.com/krishsat9937/voice_chatbot/blob/main/backend/main.py)
  - [requirements.txt](https://github.com/krishsat9937/voice_chatbot/blob/main/backend/requirements.txt)
  - [start-fastapi.sh](https://github.com/krishsat9937/voice_chatbot/blob/main/backend/start-fastapi.sh)
  - **api**
  - **data**
  - **models**
  - **tests**
  - **utils**
- **evaluations**
  - [ASR_transcription_analysis.csv](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/ASR_transcription_analysis.csv)
  - [Extracted_Symptoms_Result.csv](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/Extracted_Symptoms_Result.csv)
  - [ICD10_Evaluation_Report.ipynb](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/ICD10_Evaluation_Report.ipynb)
  - [LLM_symptom_extractions.csv](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/LLM_symptom_extractions.csv)
  - [combine.sh](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/combine.sh)
  - [diagnosis_50_samples.csv](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/diagnosis_50_samples.csv)
  - [evaluate_symptom_extraction_trulens.py](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/evaluate_symptom_extraction_trulens.py)
  - [generate_conversation_corrected.py](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/generate_conversation_corrected.py)
  - [generate_vosk_audio.py](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/generate_vosk_audio.py)
  - [icd10_rij_evaluation.ipynb](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/icd10_rij_evaluation.ipynb)
  - [powertop.html](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/powertop.html)
  - [resource_snaphsot.log](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/resource_snaphsot.log)
  - [symptom_extraction_evaluation.ipynb](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/symptom_extraction_evaluation.ipynb)
  - [symptom_extraction_results.csv](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/symptom_extraction_results.csv)
  - [syntheticData.txt](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/syntheticData.txt)
  - [test_chat_from_csv.py](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/test_chat_from_csv.py)
  - [test_transcribe_vosk.py](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/test_transcribe_vosk.py)
  - [transcription_result_final.csv](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/transcription_result_final.csv)
  - [tts_generation_log.txt](https://github.com/krishsat9937/voice_chatbot/blob/main/evaluations/tts_generation_log.txt)
- **frontend**
  - [.gitignore](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/.gitignore)
  - [Dockerfile](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/Dockerfile)
  - [README.md](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/README.md)
  - [package.json](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/package.json)
  - [postcss.config.js](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/postcss.config.js)
  - [tailwind.config.js](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/tailwind.config.js)
  - [tsconfig.json](https://github.com/krishsat9937/voice_chatbot/blob/main/frontend/tsconfig.json)
  - **public**
  - **src**
```