from django.conf import settings
import re
import random


class AIService:
    """AI evaluation service"""
    
    _client = None
    
    @classmethod
    def get_client(cls):
        if cls._client:
            return cls._client
        try:
            from openai import OpenAI
            api_key = getattr(settings, 'OPENAI_API_KEY', '')
            print(f"[AI] API Key exists: {bool(api_key)}, length: {len(api_key) if api_key else 0}")
            if not api_key:
                print("[AI] No API key found!")
                return None
            cls._client = OpenAI(api_key=api_key)
            print("[AI] OpenAI client created successfully")
            return cls._client
        except Exception as e:
            print(f"[AI] OpenAI client error: {e}")
            return None
    
    @staticmethod
    def mock_result():
        """Return mock result when AI unavailable"""
        score = random.randint(50, 85)
        print(f"[AI] Using MOCK result: {score}%")
        return {'score': score, 'feedback': f'Natija: {score}% (AI baholash mavjud emas)'}
    
    @classmethod
    def evaluate(cls, task, answers):
        """Route to appropriate evaluator"""
        print(f"[AI] Evaluating task type: {task.task_type}")
        evaluators = {
            'translation': cls.evaluate_translation,
            'synonyms': cls.evaluate_synonyms,
            'speaking': cls.evaluate_speaking,
            'writing': cls.evaluate_writing,
            'conversation': cls.evaluate_conversation,
            'video': cls.evaluate_video,
        }
        
        evaluator = evaluators.get(task.task_type)
        if evaluator:
            return evaluator(task, answers)
        print(f"[AI] No evaluator for task type: {task.task_type}")
        return cls.mock_result()
    
    @classmethod
    def evaluate_translation(cls, task, answers):
        """English to Uzbek translation - answer must be in Uzbek"""
        client = cls.get_client()
        if not client:
            return cls.mock_result()
        
        original = task.content.get('text', '') if task.content else ''
        translation = answers.get('translation', '')
        
        prompt = f"""Evaluate this English to Uzbek translation.

ORIGINAL ENGLISH TEXT:
{original}

STUDENT'S UZBEK TRANSLATION:
{translation}

RULES:
- Translation MUST be in Uzbek. If in English or other language = 0%
- Check accuracy of meaning
- Check Uzbek grammar

Score: XX%
Feedback: <brief feedback in Uzbek>"""

        try:
            print("[AI] Sending translation evaluation request...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            result = cls.parse_response(response.choices[0].message.content)
            print(f"[AI] Translation result: {result}")
            return result
        except Exception as e:
            print(f"[AI] Translation evaluation error: {e}")
            return cls.mock_result()
    
    @classmethod
    def evaluate_synonyms(cls, task, answers):
        """Find English synonyms - answer must be in English"""
        client = cls.get_client()
        if not client:
            return cls.mock_result()
        
        word = task.content.get('word', '') if task.content else ''
        student_answer = answers.get('synonyms', '')
        
        prompt = f"""Evaluate English synonyms.

WORD: {word}
STUDENT'S ANSWER: {student_answer}

STRICT RULES:
- Answer MUST be in ENGLISH. Uzbek/Russian = 0%
- Only count actual synonyms of "{word}"

Examples:
- "doctor" → "physician, medic" = correct
- "doctor" → "shifokor" = 0% (Uzbek)

Score: XX%
Feedback: <feedback in Uzbek>"""

        try:
            print("[AI] Sending synonyms evaluation request...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            result = cls.parse_response(response.choices[0].message.content)
            print(f"[AI] Synonyms result: {result}")
            return result
        except Exception as e:
            print(f"[AI] Synonyms evaluation error: {e}")
            return cls.mock_result()
    
    @classmethod
    def evaluate_speaking(cls, task, answers):
        """Speaking task - must be in English"""
        client = cls.get_client()
        if not client:
            return cls.mock_result()
        
        topic = task.content.get('topic', '') if task.content else ''
        transcript = answers.get('transcript', '')
        
        prompt = f"""Evaluate speaking response.

TOPIC: {topic}
STUDENT'S RESPONSE: {transcript}

RULES:
- Response MUST be in ENGLISH. Other languages = 0%
- Check relevance to topic
- Check grammar and vocabulary
- Minimum 30 words expected

Score: XX%
Feedback: <feedback in Uzbek>"""

        try:
            print("[AI] Sending speaking evaluation request...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            result = cls.parse_response(response.choices[0].message.content)
            print(f"[AI] Speaking result: {result}")
            return result
        except Exception as e:
            print(f"[AI] Speaking evaluation error: {e}")
            return cls.mock_result()
    
    @classmethod
    def evaluate_writing(cls, task, answers):
        """Writing task - must be in English"""
        client = cls.get_client()
        if not client:
            return cls.mock_result()
        
        prompt_text = task.content.get('prompt', '') if task.content else ''
        essay = answers.get('essay', '')
        
        prompt = f"""Evaluate writing.

TASK: {prompt_text}
STUDENT'S ESSAY: {essay}

RULES:
- Must be in ENGLISH. Other languages = 0%
- Check relevance to task
- Check grammar, vocabulary, structure
- Word count matters: <50 words = max 50%

Score: XX%
Feedback: <feedback in Uzbek>"""

        try:
            print("[AI] Sending writing evaluation request...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            result = cls.parse_response(response.choices[0].message.content)
            print(f"[AI] Writing result: {result}")
            return result
        except Exception as e:
            print(f"[AI] Writing evaluation error: {e}")
            return cls.mock_result()
    
    @classmethod
    def evaluate_conversation(cls, task, answers):
        """Conversation Q&A - must be in English"""
        client = cls.get_client()
        if not client:
            return cls.mock_result()
        
        qa_pairs = "\n".join([f"Q: {k}\nA: {v}" for k, v in answers.items()])
        
        prompt = f"""Evaluate conversation answers.

{qa_pairs}

RULES:
- Answers MUST be in ENGLISH. Other languages = 0%
- Check if answers are relevant
- Check grammar

Score: XX%
Feedback: <feedback in Uzbek>"""

        try:
            print("[AI] Sending conversation evaluation request...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            result = cls.parse_response(response.choices[0].message.content)
            print(f"[AI] Conversation result: {result}")
            return result
        except Exception as e:
            print(f"[AI] Conversation evaluation error: {e}")
            return cls.mock_result()
    
    @classmethod
    def evaluate_video(cls, task, answers):
        """Video retelling - must be in English"""
        client = cls.get_client()
        if not client:
            return cls.mock_result()
        
        topic = task.content.get('topic', '') if task.content else ''
        retelling = answers.get('retelling', '')
        
        prompt = f"""Evaluate video retelling.

VIDEO TOPIC: {topic}
STUDENT'S RETELLING: {retelling}

RULES:
- Must be in ENGLISH. Other languages = 0%
- Check comprehension of topic
- Check grammar

Score: XX%
Feedback: <feedback in Uzbek>"""

        try:
            print("[AI] Sending video evaluation request...")
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            result = cls.parse_response(response.choices[0].message.content)
            print(f"[AI] Video result: {result}")
            return result
        except Exception as e:
            print(f"[AI] Video evaluation error: {e}")
            return cls.mock_result()
    
    @staticmethod
    def parse_response(content):
        """Extract score and feedback from AI response"""
        print(f"[AI] Parsing response: {content[:200]}...")
        score_match = re.search(r'Score:\s*(\d+)%', content, re.IGNORECASE)
        feedback_match = re.search(r'Feedback:\s*(.+)', content, re.IGNORECASE | re.DOTALL)
        
        score = int(score_match.group(1)) if score_match else 50
        feedback = feedback_match.group(1).strip() if feedback_match else content
        
        return {'score': min(max(score, 0), 100), 'feedback': feedback}
