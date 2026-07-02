from django.core.management.base import BaseCommand
from api.models import Badge, Unit, Task, TaskQuestion, Vocabulary, MedicalIdiom, PhrasalVerb


class Command(BaseCommand):
    help = 'Seed database with initial data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')
        
        # Badges
        Badge.objects.all().delete()
        badges = [
            {'name': 'Boshlang\'ich', 'description': 'Birinchi topshiriqni bajardingiz', 'icon': '🎯', 'requirement': 'first_task'},
            {'name': 'Faol', 'description': '10 ta topshiriq bajardingiz', 'icon': '⭐', 'requirement': '10_tasks'},
            {'name': 'Ustoz', 'description': '50 ta topshiriq bajardingiz', 'icon': '🏆', 'requirement': '50_tasks'},
            {'name': 'Mukammal', 'description': '100% natija oldingiz', 'icon': '💯', 'requirement': 'perfect_score'},
            {'name': 'Izchil', 'description': '7 kun ketma-ket o\'qidingiz', 'icon': '🔥', 'requirement': '7_day_streak'},
        ]
        for b in badges:
            Badge.objects.create(**b)
        self.stdout.write(self.style.SUCCESS('✓ Badges'))
        
        # Units
        Unit.objects.all().delete()
        units = [
            {'number': 1, 'title': 'Simple Tenses in the Active Voice', 'description': 'Present Simple, Past Simple, Future Simple'},
            {'number': 2, 'title': 'Continuous Tenses in the Active Voice', 'description': 'Present, Past, Future Continuous'},
            {'number': 3, 'title': 'Perfect Tenses in the Active Voice', 'description': 'Present, Past, Future Perfect'},
            {'number': 4, 'title': 'Perfect Continuous Tenses in the Active Voice', 'description': 'Present, Past, Future Perfect Continuous'},
            {'number': 5, 'title': 'Simple Tenses in the Passive Voice', 'description': 'Present, Past, Future Simple Passive'},
            {'number': 6, 'title': 'Continuous Tenses in the Passive Voice', 'description': 'Present, Past Continuous Passive'},
            {'number': 7, 'title': 'Perfect Tenses in the Passive Voice', 'description': 'Present, Past, Future Perfect Passive'},
            {'number': 8, 'title': 'Sequence of Tenses', 'description': 'Rules of tense agreement'},
            {'number': 9, 'title': 'Direct and Reported Speech', 'description': 'Changing direct to reported speech'},
            {'number': 10, 'title': 'Direct Interrogative and Imperative Speech', 'description': 'Reported questions and commands'},
            {'number': 11, 'title': 'Subjunctive Mood', 'description': 'Wishes and hypothetical situations'},
            {'number': 12, 'title': 'Indicative and Imperative Mood', 'description': 'Statements and commands'},
            {'number': 13, 'title': 'Gerund', 'description': 'Verb forms ending in -ing as nouns'},
            {'number': 14, 'title': 'Infinitive', 'description': 'Base form of verb with "to"'},
            {'number': 15, 'title': 'Participle', 'description': 'Present and past participles'},
        ]
        for u in units:
            Unit.objects.create(**u)
        self.stdout.write(self.style.SUCCESS('✓ Units'))
        
        # Tasks - 13 per unit
        tasks = [
            {'number': 1, 'title': 'Fill in the blanks', 'task_type': 'fill_blank', 'points': 10, 'is_ai_evaluated': False},
            {'number': 2, 'title': 'Identify the tense', 'task_type': 'multiple_choice', 'points': 10, 'is_ai_evaluated': False},
            {'number': 3, 'title': 'Change the form', 'task_type': 'fill_blank', 'points': 10, 'is_ai_evaluated': False},
            {'number': 4, 'title': 'Choose the correct answer', 'task_type': 'multiple_choice', 'points': 10, 'is_ai_evaluated': False},
            {'number': 5, 'title': 'Read and translate', 'task_type': 'translation', 'points': 15, 'is_ai_evaluated': True},
            {'number': 6, 'title': 'Topical vocabulary', 'task_type': 'matching', 'points': 10, 'is_ai_evaluated': False},
            {'number': 7, 'title': 'Match the words', 'task_type': 'matching', 'points': 10, 'is_ai_evaluated': False},
            {'number': 8, 'title': 'Complete the sentences', 'task_type': 'fill_blank', 'points': 10, 'is_ai_evaluated': False},
            {'number': 9, 'title': 'Find synonyms', 'task_type': 'synonyms', 'points': 15, 'is_ai_evaluated': True},
            {'number': 10, 'title': 'Conversation questions', 'task_type': 'conversation', 'points': 15, 'is_ai_evaluated': True},
            {'number': 11, 'title': 'Speaking practice', 'task_type': 'speaking', 'points': 20, 'is_ai_evaluated': True},
            {'number': 12, 'title': 'Writing task', 'task_type': 'writing', 'points': 20, 'is_ai_evaluated': True},
            {'number': 13, 'title': 'Video retelling', 'task_type': 'video', 'points': 20, 'is_ai_evaluated': True},
        ]
        for unit in Unit.objects.all():
            for t in tasks:
                Task.objects.create(unit=unit, **t)
        self.stdout.write(self.style.SUCCESS('✓ Tasks'))
        
        # Questions for all units
        self.create_all_questions()
        
        # Vocabulary
        Vocabulary.objects.all().delete()
        vocab = [
            {'word': 'Abdomen', 'translation': 'Qorin', 'definition': 'Body part below chest'},
            {'word': 'Anesthesia', 'translation': 'Anesteziya', 'definition': 'Loss of sensation'},
            {'word': 'Biopsy', 'translation': 'Biopsiya', 'definition': 'Tissue sample removal'},
            {'word': 'Cardiac', 'translation': 'Yurakka oid', 'definition': 'Heart-related'},
            {'word': 'Diagnosis', 'translation': 'Tashxis', 'definition': 'Disease identification'},
            {'word': 'Emergency', 'translation': 'Shoshilinch', 'definition': 'Urgent situation'},
            {'word': 'Fracture', 'translation': 'Sinish', 'definition': 'Broken bone'},
            {'word': 'Hemorrhage', 'translation': 'Qon ketish', 'definition': 'Heavy bleeding'},
            {'word': 'Injection', 'translation': 'Ukol', 'definition': 'Medicine by needle'},
            {'word': 'Laboratory', 'translation': 'Laboratoriya', 'definition': 'Testing place'},
        ]
        for v in vocab:
            Vocabulary.objects.create(**v)
        self.stdout.write(self.style.SUCCESS('✓ Vocabulary'))
        
        # Idioms
        MedicalIdiom.objects.all().delete()
        idioms = [
            {'idiom': 'A clean bill of health', 'meaning': 'Good health report', 'example': 'He got a clean bill of health.'},
            {'idiom': 'Under the weather', 'meaning': 'Feeling ill', 'example': 'I\'m under the weather.'},
            {'idiom': 'Go under the knife', 'meaning': 'Have surgery', 'example': 'She went under the knife.'},
        ]
        for i in idioms:
            MedicalIdiom.objects.create(**i)
        self.stdout.write(self.style.SUCCESS('✓ Idioms'))
        
        # Phrasal verbs
        PhrasalVerb.objects.all().delete()
        pvs = [
            {'verb': 'Break out', 'meaning': 'Suddenly develop', 'example': 'She broke out in hives.'},
            {'verb': 'Come down with', 'meaning': 'Become ill', 'example': 'He came down with flu.'},
            {'verb': 'Pass out', 'meaning': 'Lose consciousness', 'example': 'She passed out.'},
        ]
        for p in pvs:
            PhrasalVerb.objects.create(**p)
        self.stdout.write(self.style.SUCCESS('✓ Phrasal verbs'))
        
        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully!'))
    
    def create_all_questions(self):
        """Create questions for all 15 units, all 13 tasks each"""
        
        # Question data for each unit
        all_questions = {
            1: {  # Simple Tenses
                1: [  # Fill in blanks
                    ('He _____ (receive) a new kidney from his brother.', 'received'),
                    ('He _____ (injure) his back lifting the table.', 'injured'),
                    ('She _____ (recover) from her concussion.', 'recovered'),
                    ('It was so hot that he _____ (faint).', 'fainted'),
                    ('Her condition _____ (require) surgery.', 'required'),
                    ('She _____ (suffer) from poor circulation.', 'suffered'),
                    ('She _____ (respond) well to her diet.', 'responded'),
                    ('The embryo _____ (develop) normally.', 'developed'),
                    ('His tibia _____ (fracture) in two places.', 'fractured'),
                    ('The patient _____ (react) badly to penicillin.', 'reacted'),
                ],
                2: [  # Identify tense (with options)
                    ('Does he go to hospital every day?', 'Present Simple', ['Present Simple', 'Past Simple', 'Future Simple', 'Present Continuous']),
                    ('An apple a day keeps the doctor away.', 'Present Simple', ['Present Simple', 'Past Simple', 'Present Perfect', 'Future Simple']),
                    ('I worked in the hospital for 15 years.', 'Past Simple', ['Present Perfect', 'Past Simple', 'Past Continuous', 'Present Simple']),
                    ('The patient will recover soon.', 'Future Simple', ['Present Simple', 'Future Simple', 'Future Continuous', 'Present Perfect']),
                    ('She takes medicine every morning.', 'Present Simple', ['Present Simple', 'Present Continuous', 'Past Simple', 'Future Simple']),
                    ('The surgeon performed the operation.', 'Past Simple', ['Present Perfect', 'Past Simple', 'Past Perfect', 'Present Simple']),
                    ('They will examine the patient tomorrow.', 'Future Simple', ['Present Simple', 'Future Simple', 'Future Perfect', 'Present Continuous']),
                    ('Water boils at 100 degrees.', 'Present Simple', ['Present Simple', 'Present Continuous', 'Present Perfect', 'Past Simple']),
                ],
                3: [  # Change form
                    ('Murod _____ (be) a salesman.', 'is'),
                    ('Every day he _____ (call) people up.', 'calls'),
                    ('He _____ (offer) them products.', 'offers'),
                    ('Usually he _____ (work) from home.', 'works'),
                    ('Last Monday he _____ (visit) a client.', 'visited'),
                    ('Tomorrow he _____ (start) a new project.', 'will start'),
                    ('Next week they _____ (have) a conference.', 'will have'),
                    ('He _____ (not/like) cold weather.', 'does not like'),
                ],
                4: [  # Multiple choice
                    ('He _____ to school every day.', 'goes', ['go', 'goes', 'going', 'went']),
                    ('She _____ a doctor last year.', 'became', ['becomes', 'become', 'became', 'becoming']),
                    ('They _____ the exam next week.', 'will take', ['take', 'took', 'will take', 'taking']),
                    ('The sun _____ in the east.', 'rises', ['rise', 'rises', 'rose', 'rising']),
                    ('I _____ my homework yesterday.', 'did', ['do', 'does', 'did', 'done']),
                    ('She _____ medicine twice a day.', 'takes', ['take', 'takes', 'took', 'taking']),
                    ('We _____ the doctor tomorrow.', 'will see', ['see', 'saw', 'will see', 'seeing']),
                    ('The patient _____ well last night.', 'slept', ['sleep', 'sleeps', 'slept', 'sleeping']),
                ],
                5: [  # Read and translate (AI)
                    ('Translate: "My name is Aziz. I am a first-year medical student. I want to become a skilled doctor."', 'AI_EVALUATED'),
                    ('Translate: "Every day I attend classes at the medical university. I study anatomy and physiology."', 'AI_EVALUATED'),
                    ('Translate: "Yesterday I visited the hospital for practical training."', 'AI_EVALUATED'),
                ],
                6: [  # Vocabulary
                    ('Higher State Educational Establishment', 'Oliy davlat ta\'lim muassasasi'),
                    ('extra lessons', 'qo\'shimcha darslar'),
                    ('deep knowledge', 'chuqur bilim'),
                    ('skilled doctor', 'malakali shifokor'),
                    ('fellow-students', 'kursdoshlar'),
                    ('medical practice', 'tibbiy amaliyot'),
                    ('health care', 'sog\'liqni saqlash'),
                    ('prescription', 'retsept'),
                    ('recovery', 'tuzalish'),
                    ('diagnosis', 'tashxis'),
                ],
                7: [  # Match definitions
                    ('surgeon', 'a doctor who performs operations'),
                    ('prescription', 'a written order for medicine'),
                    ('patient', 'a person receiving medical treatment'),
                    ('symptom', 'a sign of illness'),
                    ('diagnosis', 'identification of a disease'),
                    ('treatment', 'medical care given to a patient'),
                    ('recovery', 'return to good health'),
                    ('injection', 'medicine given with a needle'),
                ],
                8: [  # Complete sentences
                    ('_____ must have deep knowledge of medicine.', 'A good doctor'),
                    ('When I have _____ I watch TV or visit friends.', 'free time'),
                    ('My working day begins _____ because classes start at 8:30.', 'early'),
                    ('Physical exercises are _____ for health protection.', 'necessary'),
                    ('We have several _____ and a lecture every day.', 'practical classes'),
                    ('Medical students _____ that it is not easy to be a specialist.', 'understand'),
                ],
                9: [  # Find synonyms (AI)
                    ('Find synonyms from the text for: doctor, illness, medicine, hospital', 'AI_EVALUATED'),
                    ('Find synonyms for: study, work, help, important', 'AI_EVALUATED'),
                ],
                10: [  # Conversation (AI)
                    ('How old are you?', 'AI_EVALUATED'),
                    ('What would you like to be?', 'AI_EVALUATED'),
                    ('Where are you from?', 'AI_EVALUATED'),
                    ('When were you born?', 'AI_EVALUATED'),
                    ('How many people are in your family?', 'AI_EVALUATED'),
                    ('What is your mother\'s occupation?', 'AI_EVALUATED'),
                    ('Do you have brothers or sisters?', 'AI_EVALUATED'),
                    ('What subjects do you study?', 'AI_EVALUATED'),
                ],
                11: [  # Speaking (AI)
                    ('Talk about your dream job – Doctor. Say: what it is, what it is like, what qualification you need, why it is perfect for you. Speak for 2 minutes.', 'AI_EVALUATED'),
                ],
                12: [  # Writing (AI)
                    ('Write an essay (150-200 words) about "Why I want to become a doctor". Include your motivation, goals, and plans.', 'AI_EVALUATED'),
                ],
                13: [  # Video (AI)
                    ('Watch the video about "A Day in the Life of a Medical Student" and retell what it is about.', 'AI_EVALUATED'),
                ],
            },
            2: {  # Continuous Tenses
                1: [
                    ('The doctor _____ (examine) the patient now.', 'is examining'),
                    ('They _____ (wait) for the results now.', 'are waiting'),
                    ('She _____ (study) when I called her.', 'was studying'),
                    ('The nurse _____ (prepare) the injection now.', 'is preparing'),
                    ('We _____ (work) on a new treatment.', 'are working'),
                    ('The patient _____ (sleep) when the doctor arrived.', 'was sleeping'),
                    ('At 8 PM tomorrow, I _____ (attend) the conference.', 'will be attending'),
                    ('He _____ (recover) well from surgery.', 'is recovering'),
                    ('The surgeons _____ (operate) when the power went out.', 'were operating'),
                    ('She _____ (take) her medication now.', 'is taking'),
                ],
                2: [
                    ('The nurse is checking blood pressure.', 'Present Continuous', ['Present Simple', 'Present Continuous', 'Past Continuous', 'Future Continuous']),
                    ('They were discussing the diagnosis.', 'Past Continuous', ['Present Continuous', 'Past Continuous', 'Past Simple', 'Present Perfect']),
                    ('She will be having surgery tomorrow.', 'Future Continuous', ['Future Simple', 'Future Continuous', 'Present Continuous', 'Future Perfect']),
                    ('The doctors are treating patients today.', 'Present Continuous', ['Present Simple', 'Present Continuous', 'Present Perfect', 'Past Simple']),
                    ('He was recovering when complications appeared.', 'Past Continuous', ['Past Simple', 'Past Continuous', 'Past Perfect', 'Present Continuous']),
                    ('I am waiting for the doctor now.', 'Present Continuous', ['Present Simple', 'Present Continuous', 'Past Continuous', 'Future Simple']),
                    ('They will be performing surgery at noon.', 'Future Continuous', ['Future Simple', 'Future Continuous', 'Present Continuous', 'Future Perfect']),
                ],
                3: [
                    ('This time next week, I _____ (study) for exams.', 'will be studying'),
                    ('At 9 AM tomorrow, the surgeon _____ (perform) the operation.', 'will be performing'),
                    ('Next month, they _____ (work) at the new hospital.', 'will be working'),
                    ('Tomorrow evening, she _____ (attend) a seminar.', 'will be attending'),
                    ('This time next year, he _____ (complete) his residency.', 'will be completing'),
                ],
                4: [
                    ('While I _____ the chart, the doctor came in.', 'was reading', ['read', 'was reading', 'am reading', 'will read']),
                    ('She _____ at the clinic when I saw her.', 'was working', ['works', 'was working', 'is working', 'worked']),
                    ('Look! The nurse _____ the injection.', 'is giving', ['gives', 'gave', 'is giving', 'was giving']),
                    ('They _____ experiments all day today.', 'are conducting', ['conduct', 'conducted', 'are conducting', 'were conducting']),
                ],
                5: [
                    ('Translate: "I am studying medicine at the university. Right now I am learning about the human body."', 'AI_EVALUATED'),
                    ('Translate: "Yesterday at 5 PM, I was attending a lecture on anatomy."', 'AI_EVALUATED'),
                    ('Translate: "Tomorrow at this time, I will be taking an exam."', 'AI_EVALUATED'),
                ],
                6: [
                    ('to be operating', 'operatsiya qilayotgan bo\'lmoq'),
                    ('to be recovering', 'tuzalib ketayotgan bo\'lmoq'),
                    ('continuous treatment', 'uzluksiz davolash'),
                    ('ongoing process', 'davom etayotgan jarayon'),
                    ('progressive illness', 'rivojlanayotgan kasallik'),
                    ('general practitioner', 'umumiy amaliyot shifokori'),
                    ('medical specialist', 'tibbiy mutaxassis'),
                    ('pediatrician', 'bolalar shifokori'),
                ],
                7: [
                    ('general practitioner', 'a doctor who treats common conditions'),
                    ('surgeon', 'a doctor who performs operations'),
                    ('pediatrician', 'a doctor for children'),
                    ('cardiologist', 'a doctor for heart diseases'),
                    ('neurologist', 'a doctor for nervous system'),
                    ('dermatologist', 'a doctor for skin conditions'),
                    ('psychiatrist', 'a doctor for mental health'),
                    ('anesthesiologist', 'a doctor who gives anesthesia'),
                ],
                8: [
                    ('Maria works as a nurse. She _____ (check) patients now.', 'is checking'),
                    ('Dr. Smith _____ (perform) surgery when the emergency call came.', 'was performing'),
                    ('The team _____ (prepare) for the next operation now.', 'is preparing'),
                    ('While she _____ (study), she also worked part-time.', 'was studying'),
                    ('Tomorrow at this time, they _____ (attend) a conference.', 'will be attending'),
                ],
                9: [
                    ('Find synonyms for: examining, treating, recovering, working', 'AI_EVALUATED'),
                    ('Find synonyms for: doctor, nurse, hospital, patient', 'AI_EVALUATED'),
                ],
                10: [
                    ('What are you studying at medical school?', 'AI_EVALUATED'),
                    ('Why did you choose to become a doctor?', 'AI_EVALUATED'),
                    ('What is your favorite subject?', 'AI_EVALUATED'),
                    ('Are you planning to specialize?', 'AI_EVALUATED'),
                    ('What challenges are you facing?', 'AI_EVALUATED'),
                    ('How do you balance studies and life?', 'AI_EVALUATED'),
                ],
                11: [
                    ('Talk about "My Future Profession". Describe what kind of doctor you want to be, what specialty interests you, and why. Speak for 2 minutes.', 'AI_EVALUATED'),
                ],
                12: [
                    ('Write a short essay (150-200 words) about "A Day in the Life of a Medical Student". Describe your typical day.', 'AI_EVALUATED'),
                ],
                13: [
                    ('Watch the video about medical professions and answer: What different types of doctors did you see? What are their responsibilities?', 'AI_EVALUATED'),
                ],
            },
            3: {  # Perfect Tenses
                1: [
                    ('The doctor _____ (examine) 20 patients today.', 'has examined'),
                    ('She _____ (work) in this hospital since 2010.', 'has worked'),
                    ('They _____ (finish) the operation before noon.', 'had finished'),
                    ('By next year, he _____ (complete) his residency.', 'will have completed'),
                    ('The patient _____ (recover) completely.', 'has recovered'),
                    ('I _____ (never/see) such a case before.', 'have never seen'),
                    ('The nurse _____ (already/give) the injection.', 'has already given'),
                    ('By the time I arrived, the surgery _____ (begin).', 'had begun'),
                    ('She _____ (just/receive) the test results.', 'has just received'),
                    ('They _____ (treat) this disease many times.', 'have treated'),
                ],
                2: [
                    ('I have studied medicine for 5 years.', 'Present Perfect', ['Present Perfect', 'Past Perfect', 'Future Perfect', 'Present Simple']),
                    ('She had taken the medicine before she felt better.', 'Past Perfect', ['Present Perfect', 'Past Perfect', 'Past Simple', 'Future Perfect']),
                    ('By tomorrow, they will have finished.', 'Future Perfect', ['Future Simple', 'Future Perfect', 'Present Perfect', 'Future Continuous']),
                    ('The hospital has treated thousands of patients.', 'Present Perfect', ['Present Perfect', 'Past Simple', 'Present Simple', 'Past Perfect']),
                    ('He had worked as a surgeon before retiring.', 'Past Perfect', ['Past Simple', 'Past Perfect', 'Present Perfect', 'Past Continuous']),
                    ('Have you ever visited a cardiologist?', 'Present Perfect', ['Present Simple', 'Present Perfect', 'Past Simple', 'Past Perfect']),
                ],
                3: [
                    ('By the end of the day, she _____ (see) 30 patients.', 'will have seen'),
                    ('The doctors _____ (already/leave) when I arrived.', 'had already left'),
                    ('I _____ (not/finish) the report yet.', 'have not finished'),
                    ('By next month, we _____ (complete) the course.', 'will have completed'),
                    ('She _____ (take) her medicine before eating.', 'had taken'),
                ],
                4: [
                    ('She _____ three operations this week.', 'has performed', ['performed', 'has performed', 'had performed', 'will perform']),
                    ('By the time you arrive, I _____ the report.', 'will have finished', ['finish', 'have finished', 'will have finished', 'had finished']),
                    ('He _____ a doctor for 20 years before retiring.', 'had been', ['was', 'has been', 'had been', 'is']),
                    ('I _____ to that hospital before.', 'have never been', ['never went', 'have never been', 'had never been', 'never go']),
                ],
                5: [
                    ('Translate: "I have studied medicine for 3 years. I have learned a lot about the human body."', 'AI_EVALUATED'),
                    ('Translate: "By the time the doctor arrived, the patient had already recovered."', 'AI_EVALUATED'),
                    ('Translate: "By next year, I will have completed my medical degree."', 'AI_EVALUATED'),
                ],
                6: [
                    ('blood pressure', 'qon bosimi'),
                    ('heart rate', 'yurak urish tezligi'),
                    ('temperature', 'harorat'),
                    ('pulse', 'puls'),
                    ('respiratory rate', 'nafas olish tezligi'),
                    ('weight', 'vazn'),
                    ('height', 'bo\'y'),
                    ('oxygen level', 'kislorod darajasi'),
                ],
                7: [
                    ('hypertension', 'high blood pressure'),
                    ('tachycardia', 'fast heart rate'),
                    ('bradycardia', 'slow heart rate'),
                    ('hypothermia', 'low body temperature'),
                    ('hyperthermia', 'high body temperature'),
                    ('anemia', 'deficiency of red blood cells'),
                    ('arrhythmia', 'irregular heartbeat'),
                    ('hypoxia', 'deficiency of oxygen'),
                ],
                8: [
                    ('Have you ever _____ this symptom before?', 'experienced'),
                    ('The doctor _____ all the tests by now.', 'has completed'),
                    ('I _____ any improvement yet.', 'haven\'t seen'),
                    ('By the time she arrived, they _____ the surgery.', 'had started'),
                    ('She _____ in this hospital since 2015.', 'has worked'),
                ],
                9: [
                    ('Find synonyms for: examined, treated, recovered, completed', 'AI_EVALUATED'),
                    ('Find synonyms for: worked, studied, arrived, finished', 'AI_EVALUATED'),
                ],
                10: [
                    ('Have you ever been hospitalized? What happened?', 'AI_EVALUATED'),
                    ('Have you ever had surgery?', 'AI_EVALUATED'),
                    ('What medical check-ups have you had recently?', 'AI_EVALUATED'),
                    ('Have you ever visited a specialist?', 'AI_EVALUATED'),
                    ('What vaccinations have you received?', 'AI_EVALUATED'),
                ],
                11: [
                    ('Talk about a time when you or a family member was ill. What happened? How was the treatment? What have you learned? Speak for 2 minutes.', 'AI_EVALUATED'),
                ],
                12: [
                    ('Write a short essay about the importance of regular health check-ups. Include what tests you have had and what you have learned.', 'AI_EVALUATED'),
                ],
                13: [
                    ('Watch the video about "Doctors and Their Achievements" and retell what medical breakthroughs have been achieved.', 'AI_EVALUATED'),
                ],
            },
        }
        
        # Create questions for units 4-15 with similar structure
        for unit_num in range(4, 16):
            all_questions[unit_num] = self.get_unit_questions(unit_num)
        
        # Now create all questions in database
        for unit_num, tasks in all_questions.items():
            unit = Unit.objects.get(number=unit_num)
            for task_num, questions in tasks.items():
                task = Task.objects.get(unit=unit, number=task_num)
                for i, q in enumerate(questions, 1):
                    if len(q) == 2:  # Simple question
                        TaskQuestion.objects.create(
                            task=task,
                            question_text=q[0],
                            correct_answer=q[1],
                            order=i
                        )
                    elif len(q) == 3:  # With options
                        TaskQuestion.objects.create(
                            task=task,
                            question_text=q[0],
                            correct_answer=q[1],
                            options=q[2],
                            order=i
                        )
            self.stdout.write(self.style.SUCCESS(f'✓ Unit {unit_num} questions'))
    
    def get_unit_questions(self, unit_num):
        """Get questions for units 4-15"""
        questions = {
            4: {  # Perfect Continuous
                1: [
                    ('She _____ (work) as a nurse for 10 years.', 'has been working'),
                    ('They _____ (wait) for 2 hours when he arrived.', 'had been waiting'),
                    ('By next month, I _____ (study) medicine for 3 years.', 'will have been studying'),
                    ('The patient _____ (take) this medication since January.', 'has been taking'),
                    ('He _____ (practice) surgery for 20 years before retiring.', 'had been practicing'),
                ],
                2: [
                    ('She has been working here for 5 years.', 'Present Perfect Continuous', ['Present Continuous', 'Present Perfect Continuous', 'Past Perfect Continuous', 'Future Perfect Continuous']),
                    ('They had been waiting for an hour.', 'Past Perfect Continuous', ['Past Continuous', 'Past Perfect Continuous', 'Present Perfect Continuous', 'Past Perfect']),
                    ('By 2025, I will have been studying for 6 years.', 'Future Perfect Continuous', ['Future Continuous', 'Future Perfect', 'Future Perfect Continuous', 'Present Perfect Continuous']),
                ],
                3: [
                    ('How long _____ (you/study) English?', 'have you been studying'),
                    ('She _____ (work) all day and is very tired.', 'has been working'),
                    ('They _____ (live) here since 2010.', 'have been living'),
                ],
                4: [
                    ('I _____ for three hours.', 'have been studying', ['study', 'have studied', 'have been studying', 'am studying']),
                    ('She _____ all morning.', 'has been working', ['works', 'has worked', 'has been working', 'is working']),
                ],
                5: [
                    ('Translate: "I have been studying medicine for 3 years."', 'AI_EVALUATED'),
                    ('Translate: "She had been working as a nurse before she became a doctor."', 'AI_EVALUATED'),
                ],
                6: [
                    ('continuous process', 'uzluksiz jarayon'),
                    ('ongoing treatment', 'davom etayotgan davolash'),
                    ('chronic illness', 'surunkali kasallik'),
                    ('progressive disease', 'rivojlanuvchi kasallik'),
                ],
                7: [
                    ('chronic disease', 'a disease that lasts long'),
                    ('acute illness', 'a disease that comes suddenly'),
                    ('terminal illness', 'a disease that cannot be cured'),
                    ('contagious disease', 'a disease that spreads'),
                ],
                8: [
                    ('The patient _____ (suffer) from headaches for weeks.', 'has been suffering'),
                    ('How long _____ (you/feel) this pain?', 'have you been feeling'),
                ],
                9: [('Find synonyms for: working, studying, waiting, suffering', 'AI_EVALUATED')],
                10: [
                    ('How long have you been studying medicine?', 'AI_EVALUATED'),
                    ('What have you been working on lately?', 'AI_EVALUATED'),
                ],
                11: [('Talk about your medical studies. How long have you been studying? What have you been focusing on?', 'AI_EVALUATED')],
                12: [('Write about a medical case you have been following.', 'AI_EVALUATED')],
                13: [('Watch the video about chronic diseases and explain treatments.', 'AI_EVALUATED')],
            },
            5: {  # Passive Simple
                1: [
                    ('The patient _____ (examine) by the doctor every week.', 'is examined'),
                    ('The medicine _____ (prescribe) yesterday.', 'was prescribed'),
                    ('The operation _____ (perform) next Monday.', 'will be performed'),
                    ('Many diseases _____ (cure) with antibiotics.', 'are cured'),
                    ('The diagnosis _____ (confirm) by the specialist.', 'was confirmed'),
                ],
                2: [
                    ('The patient is examined by the doctor.', 'Present Simple Passive', ['Present Simple Active', 'Present Simple Passive', 'Past Simple Passive', 'Future Simple Passive']),
                    ('The surgery was performed yesterday.', 'Past Simple Passive', ['Present Simple Passive', 'Past Simple Passive', 'Past Simple Active', 'Future Simple Passive']),
                ],
                3: [
                    ('Change to passive: The doctor examines the patient.', 'The patient is examined by the doctor'),
                    ('Change to passive: The nurse gave the injection.', 'The injection was given by the nurse'),
                ],
                4: [
                    ('The operation _____ by Dr. Smith.', 'was performed', ['performed', 'was performed', 'is performing', 'performs']),
                    ('English _____ in many countries.', 'is spoken', ['speaks', 'spoke', 'is spoken', 'is speaking']),
                ],
                5: [
                    ('Translate: "The patient is examined by the doctor every day."', 'AI_EVALUATED'),
                    ('Translate: "The medicine was prescribed by the physician."', 'AI_EVALUATED'),
                ],
                6: [
                    ('to be treated', 'davolanmoq'),
                    ('to be examined', 'ko\'rilmoq'),
                    ('to be hospitalized', 'kasalxonaga yotqizilmoq'),
                ],
                7: [
                    ('ambulance', 'a vehicle for transporting sick people'),
                    ('stretcher', 'a frame for carrying patients'),
                    ('wheelchair', 'a chair with wheels'),
                ],
                8: [
                    ('The hospital _____ (build) in 1990.', 'was built'),
                    ('The new wing _____ (open) next year.', 'will be opened'),
                ],
                9: [('Find passive forms for: examine, treat, prescribe, diagnose', 'AI_EVALUATED')],
                10: [
                    ('How are patients treated in your country?', 'AI_EVALUATED'),
                    ('What procedures are commonly performed?', 'AI_EVALUATED'),
                ],
                11: [('Describe a medical procedure using passive voice.', 'AI_EVALUATED')],
                12: [('Write about how diseases are diagnosed and treated.', 'AI_EVALUATED')],
                13: [('Watch the video and describe using passive voice.', 'AI_EVALUATED')],
            },
            6: {  # Passive Continuous
                1: [
                    ('The patient _____ (examine) right now.', 'is being examined'),
                    ('The surgery _____ (perform) when I arrived.', 'was being performed'),
                    ('New treatments _____ (develop) by researchers.', 'are being developed'),
                    ('The medicine _____ (test) when the error was found.', 'was being tested'),
                ],
                2: [
                    ('The patient is being examined now.', 'Present Continuous Passive', ['Present Simple Passive', 'Present Continuous Passive', 'Past Continuous Passive', 'Future Continuous Passive']),
                    ('The surgery was being performed.', 'Past Continuous Passive', ['Present Continuous Passive', 'Past Continuous Passive', 'Past Simple Passive', 'Present Perfect Passive']),
                ],
                3: [
                    ('Change to passive: They are treating the patient.', 'The patient is being treated'),
                    ('Change to passive: The doctors were discussing the case.', 'The case was being discussed'),
                ],
                4: [('The new hospital _____ now.', 'is being built', ['builds', 'is built', 'is being built', 'was built'])],
                5: [('Translate: "The patient is being examined by the doctor now."', 'AI_EVALUATED')],
                6: [
                    ('being treated', 'davolanayotgan'),
                    ('being examined', 'tekshirilayotgan'),
                ],
                7: [
                    ('ICU', 'Intensive Care Unit'),
                    ('ER', 'Emergency Room'),
                    ('OR', 'Operating Room'),
                ],
                8: [('While the patient _____ (operate on), complications arose.', 'was being operated on')],
                9: [('Find passive continuous forms for: treat, examine, operate', 'AI_EVALUATED')],
                10: [('What research is being conducted in medicine today?', 'AI_EVALUATED')],
                11: [('Describe a procedure you observed using passive continuous.', 'AI_EVALUATED')],
                12: [('Write about current medical research being conducted.', 'AI_EVALUATED')],
                13: [('Watch the video and describe what was being shown.', 'AI_EVALUATED')],
            },
            7: {  # Passive Perfect
                1: [
                    ('The patient _____ (treat) successfully.', 'has been treated'),
                    ('The surgery _____ (complete) before they arrived.', 'had been completed'),
                    ('By next week, all patients _____ (vaccinate).', 'will have been vaccinated'),
                ],
                2: [('The patient has been treated.', 'Present Perfect Passive', ['Present Perfect Active', 'Present Perfect Passive', 'Past Perfect Passive', 'Future Perfect Passive'])],
                3: [('Change to passive: They have examined the patient.', 'The patient has been examined')],
                4: [('The medicine _____ already.', 'has been given', ['gave', 'has given', 'has been given', 'is given'])],
                5: [('Translate: "The patient has been treated successfully."', 'AI_EVALUATED')],
                6: [
                    ('has been treated', 'davolangan'),
                    ('had been examined', 'tekshirilgan edi'),
                ],
                7: [
                    ('vaccination', 'giving a vaccine'),
                    ('immunization', 'making immune'),
                ],
                8: [('By the time we arrived, the operation _____ (finish).', 'had been finished')],
                9: [('Find passive perfect forms for: treat, examine, complete', 'AI_EVALUATED')],
                10: [('What medical advances have been made recently?', 'AI_EVALUATED')],
                11: [('Talk about what has been achieved in medicine.', 'AI_EVALUATED')],
                12: [('Write about a disease that has been eradicated.', 'AI_EVALUATED')],
                13: [('Watch the video about achievements and describe what has been accomplished.', 'AI_EVALUATED')],
            },
            8: {  # Sequence of Tenses
                1: [
                    ('He said that he _____ (be) a doctor.', 'was'),
                    ('She told me that she _____ (work) at the hospital.', 'worked'),
                    ('The doctor said the patient _____ (recover) soon.', 'would recover'),
                    ('They explained they _____ (perform) the surgery.', 'had performed'),
                ],
                2: [('He said, "I am a doctor." - He said he _____ a doctor.', 'was', ['is', 'was', 'will be', 'had been'])],
                3: [
                    ('"I work here." → She said she _____ there.', 'worked'),
                    ('"I will call you." → He said he _____ me.', 'would call'),
                ],
                4: [('She said she _____ the doctor the day before.', 'had seen', ['saw', 'has seen', 'had seen', 'sees'])],
                5: [('Translate the reported speech: "He said he was a doctor."', 'AI_EVALUATED')],
                6: [
                    ('direct speech', 'to\'g\'ridan-to\'g\'ri nutq'),
                    ('reported speech', 'o\'zlashtirma nutq'),
                ],
                7: [
                    ('reporting verb', 'a verb to introduce reported speech'),
                    ('time marker', 'a word indicating when'),
                ],
                8: [
                    ('She said she _____ (be) tired.', 'was'),
                    ('He told me he _____ (go) to the hospital.', 'had gone'),
                ],
                9: [('Find the correct sequence of tenses for given sentences', 'AI_EVALUATED')],
                10: [('What did your doctor tell you at your last visit?', 'AI_EVALUATED')],
                11: [('Retell a conversation with a doctor using reported speech.', 'AI_EVALUATED')],
                12: [('Write a dialogue and convert it to reported speech.', 'AI_EVALUATED')],
                13: [('Watch the video and report what was said.', 'AI_EVALUATED')],
            },
            9: {  # Direct and Reported Speech
                1: [
                    ('"I am a doctor." → He said he _____ a doctor.', 'was'),
                    ('"I work here." → She said she _____ there.', 'worked'),
                    ('"I will call you." → He said he _____ me.', 'would call'),
                    ('"I have finished." → She said she _____.', 'had finished'),
                ],
                2: [('"I am studying."', 'She said she was studying.', ['She said she is studying.', 'She said she was studying.', 'She said she had studied.', 'She said she studies.'])],
                3: [
                    ('"I can help." → He said he _____ help.', 'could'),
                    ('"I must take medicine." → He said he _____ take medicine.', 'had to'),
                ],
                4: [('She said, "I _____ the exam."', 'had passed', ['pass', 'passed', 'had passed', 'have passed'])],
                5: [('Translate: "She said she was a nurse."', 'AI_EVALUATED')],
                6: [
                    ('say', 'demoq'),
                    ('tell', 'aytmoq'),
                    ('ask', 'so\'ramoq'),
                ],
                7: [
                    ('announce', 'make known publicly'),
                    ('declare', 'state officially'),
                    ('explain', 'make clear'),
                ],
                8: [('He said, "I am sick." → He said he _____ sick.', 'was')],
                9: [('Transform direct speech to reported speech', 'AI_EVALUATED')],
                10: [('What advice did your parents give about health?', 'AI_EVALUATED')],
                11: [('Report a conversation about health.', 'AI_EVALUATED')],
                12: [('Write health advice in reported speech.', 'AI_EVALUATED')],
                13: [('Watch the video and report the main points.', 'AI_EVALUATED')],
            },
            10: {  # Interrogative and Imperative
                1: [
                    ('"Are you a doctor?" → He asked if I _____ a doctor.', 'was'),
                    ('"Where do you work?" → She asked where I _____.', 'worked'),
                    ('"Take this medicine." → The doctor told me _____ that medicine.', 'to take'),
                    ('"Don\'t smoke." → He advised me _____ smoke.', 'not to'),
                ],
                2: [('"Can you help me?"', 'She asked if I could help her.', ['She asked can I help her.', 'She asked if I could help her.', 'She asked if I can help her.', 'She asked could I help her.'])],
                3: [
                    ('"What is your name?" → He asked what my name _____.', 'was'),
                    ('"Please sit down." → She asked me _____ down.', 'to sit'),
                ],
                4: [('She asked me _____ I was feeling.', 'how', ['what', 'how', 'if', 'that'])],
                5: [('Translate the reported question and command', 'AI_EVALUATED')],
                6: [
                    ('question', 'savol'),
                    ('command', 'buyruq'),
                    ('request', 'iltimos'),
                ],
                7: [
                    ('interrogative', 'relating to questions'),
                    ('imperative', 'relating to commands'),
                ],
                8: [('"Where is the hospital?" → He asked where the hospital _____.', 'was')],
                9: [('Transform questions to reported speech', 'AI_EVALUATED')],
                10: [('What questions do doctors usually ask patients?', 'AI_EVALUATED')],
                11: [('Practice asking and answering medical questions.', 'AI_EVALUATED')],
                12: [('Write a dialogue with questions and commands, then report.', 'AI_EVALUATED')],
                13: [('Watch the video and report questions and instructions.', 'AI_EVALUATED')],
            },
            11: {  # Subjunctive Mood
                1: [
                    ('I wish I _____ (be) a doctor.', 'were'),
                    ('If I _____ (have) more time, I would study more.', 'had'),
                    ('The doctor suggested he _____ (take) rest.', 'take'),
                    ('I wish she _____ (can) recover faster.', 'could'),
                ],
                2: [('I wish I were a doctor.', 'Subjunctive', ['Indicative', 'Subjunctive', 'Imperative', 'Conditional'])],
                3: [
                    ('If he _____ (be) here, he would help.', 'were'),
                    ('It is essential that the patient _____ (follow) treatment.', 'follow'),
                ],
                4: [('I wish I _____ more about medicine.', 'knew', ['know', 'knew', 'known', 'knowing'])],
                5: [('Translate: "I wish I were a doctor."', 'AI_EVALUATED')],
                6: [
                    ('wish', 'tilak'),
                    ('suggestion', 'taklif'),
                    ('recommendation', 'tavsiya'),
                ],
                7: [
                    ('hypothetical', 'based on assumption'),
                    ('conditional', 'depending on circumstances'),
                ],
                8: [('I would go to hospital if I _____ (feel) worse.', 'felt')],
                9: [('Identify subjunctive mood in sentences', 'AI_EVALUATED')],
                10: [('What do you wish you knew more about in medicine?', 'AI_EVALUATED')],
                11: [('Talk about what you would do if you were a famous doctor.', 'AI_EVALUATED')],
                12: [('Write about changes you wish would happen in healthcare.', 'AI_EVALUATED')],
                13: [('Watch the video and discuss what should be improved.', 'AI_EVALUATED')],
            },
            12: {  # Indicative and Imperative
                1: [
                    ('_____ (take) your medicine twice a day.', 'Take'),
                    ('_____ (not/forget) your appointment.', 'Don\'t forget'),
                    ('_____ (rest) well before surgery.', 'Rest'),
                    ('_____ (drink) plenty of water.', 'Drink'),
                ],
                2: [
                    ('Take your medicine!', 'Imperative', ['Indicative', 'Subjunctive', 'Imperative', 'Conditional']),
                    ('She takes medicine every day.', 'Indicative', ['Indicative', 'Subjunctive', 'Imperative', 'Conditional']),
                ],
                3: [
                    ('_____ (call) the doctor if symptoms persist.', 'Call'),
                    ('_____ (not/skip) doses.', 'Don\'t skip'),
                ],
                4: [('_____ quiet in the hospital.', 'Be', ['Is', 'Be', 'Being', 'Been'])],
                5: [('Translate the commands: "Take medicine. Don\'t smoke."', 'AI_EVALUATED')],
                6: [
                    ('command', 'buyruq'),
                    ('instruction', 'ko\'rsatma'),
                    ('order', 'farmoyish'),
                ],
                7: [
                    ('indicative mood', 'states facts'),
                    ('imperative mood', 'gives commands'),
                ],
                8: [('_____ (follow) the prescribed diet.', 'Follow')],
                9: [('Identify mood in given sentences', 'AI_EVALUATED')],
                10: [('What instructions do doctors give patients?', 'AI_EVALUATED')],
                11: [('Give instructions on maintaining good health.', 'AI_EVALUATED')],
                12: [('Write medical instructions for a patient.', 'AI_EVALUATED')],
                13: [('Watch the video and list the health instructions.', 'AI_EVALUATED')],
            },
            13: {  # Gerund
                1: [
                    ('_____ (smoke) is harmful to health.', 'Smoking'),
                    ('She enjoys _____ (help) patients.', 'helping'),
                    ('He is good at _____ (diagnose) diseases.', 'diagnosing'),
                    ('The doctor recommended _____ (exercise) regularly.', 'exercising'),
                ],
                2: [
                    ('Smoking is harmful.', 'Subject', ['Subject', 'Object', 'Complement', 'Modifier']),
                    ('I enjoy swimming.', 'Object', ['Subject', 'Object', 'Complement', 'Modifier']),
                ],
                3: [
                    ('She avoided _____ (eat) unhealthy food.', 'eating'),
                    ('He finished _____ (examine) the patient.', 'examining'),
                ],
                4: [('_____ is good for health.', 'Walking', ['Walk', 'Walking', 'To walk', 'Walked'])],
                5: [('Translate: "Smoking is bad for health."', 'AI_EVALUATED')],
                6: [
                    ('smoking', 'chekish'),
                    ('exercising', 'mashq qilish'),
                    ('eating', 'ovqatlanish'),
                ],
                7: [('gerund', 'a verb form ending in -ing used as a noun')],
                8: [('They discussed _____ (perform) the surgery.', 'performing')],
                9: [('Find gerunds in the given text', 'AI_EVALUATED')],
                10: [('What do you enjoy doing to stay healthy?', 'AI_EVALUATED')],
                11: [('Talk about healthy activities using gerunds.', 'AI_EVALUATED')],
                12: [('Write about healthy habits using gerunds.', 'AI_EVALUATED')],
                13: [('Watch the video and describe activities using gerunds.', 'AI_EVALUATED')],
            },
            14: {  # Infinitive
                1: [
                    ('She wants _____ (become) a surgeon.', 'to become'),
                    ('He decided _____ (study) medicine.', 'to study'),
                    ('The doctor asked me _____ (wait).', 'to wait'),
                    ('It is important _____ (take) medicine on time.', 'to take'),
                ],
                2: [('She wants to become a doctor.', 'Full infinitive', ['Bare infinitive', 'Full infinitive', 'Gerund', 'Participle'])],
                3: [
                    ('She learned _____ (perform) surgery.', 'to perform'),
                    ('He hopes _____ (recover) soon.', 'to recover'),
                ],
                4: [('I need _____ the doctor.', 'to see', ['see', 'to see', 'seeing', 'saw'])],
                5: [('Translate: "I want to become a doctor."', 'AI_EVALUATED')],
                6: [
                    ('to study', 'o\'qimoq'),
                    ('to treat', 'davolamoq'),
                    ('to examine', 'tekshirmoq'),
                ],
                7: [('infinitive', 'the base form of a verb with "to"')],
                8: [('The nurse promised _____ (call) me.', 'to call')],
                9: [('Find infinitives in the given text', 'AI_EVALUATED')],
                10: [('What do you want to achieve in medicine?', 'AI_EVALUATED')],
                11: [('Talk about your goals using infinitives.', 'AI_EVALUATED')],
                12: [('Write about your plans using infinitives.', 'AI_EVALUATED')],
                13: [('Watch the video and describe what doctors planned to do.', 'AI_EVALUATED')],
            },
            15: {  # Participle
                1: [
                    ('The _____ (operate) surgeon is skilled.', 'operating'),
                    ('The _____ (break) bone needs surgery.', 'broken'),
                    ('Having _____ (examine) the patient, the doctor prescribed medicine.', 'examined'),
                    ('The _____ (recover) patient was discharged.', 'recovering'),
                ],
                2: [
                    ('The broken bone was treated.', 'Past participle', ['Present participle', 'Past participle', 'Perfect participle', 'Gerund']),
                    ('The operating surgeon is skilled.', 'Present participle', ['Present participle', 'Past participle', 'Perfect participle', 'Gerund']),
                ],
                3: [
                    ('The medicine _____ (prescribe) by the doctor helped.', 'prescribed'),
                    ('The _____ (tire) nurse finished her shift.', 'tired'),
                ],
                4: [('The _____ patient was taken to ER.', 'injured', ['injure', 'injuring', 'injured', 'injury'])],
                5: [('Translate: "The broken bone was treated."', 'AI_EVALUATED')],
                6: [
                    ('operating', 'operatsiya qilayotgan'),
                    ('broken', 'singan'),
                    ('injured', 'jarohatlanfan'),
                ],
                7: [
                    ('present participle', 'verb form ending in -ing'),
                    ('past participle', 'verb form often ending in -ed'),
                ],
                8: [('Being _____ (train) well, she handled the emergency.', 'trained')],
                9: [('Find participles in the given text', 'AI_EVALUATED')],
                10: [('Describe a medical situation using participles.', 'AI_EVALUATED')],
                11: [('Talk about procedures using participles.', 'AI_EVALUATED')],
                12: [('Write a medical case study using participles.', 'AI_EVALUATED')],
                13: [('Watch the video and describe using participles.', 'AI_EVALUATED')],
            },
        }
        return questions.get(unit_num, {})
