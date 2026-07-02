from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Badge, UserBadge, Unit, Task, TaskQuestion, UserProgress, Vocabulary, MedicalIdiom, PhrasalVerb

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    badges_count = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                  'avatar', 'points', 'level', 'streak', 'badges_count']
        read_only_fields = ['points', 'level', 'streak']
    
    def get_badges_count(self, obj):
        return obj.user_badges.count()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    password_confirm = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'first_name', 'last_name']
    
    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({'password_confirm': 'Parollar mos kelmadi'})
        return data
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user


class BadgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Badge
        fields = '__all__'


class UserBadgeSerializer(serializers.ModelSerializer):
    badge = BadgeSerializer()
    
    class Meta:
        model = UserBadge
        fields = ['id', 'badge', 'earned_at']


class TaskQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskQuestion
        fields = ['id', 'question_text', 'options', 'order']


class TaskSerializer(serializers.ModelSerializer):
    questions = TaskQuestionSerializer(many=True, read_only=True)
    
    class Meta:
        model = Task
        fields = ['id', 'unit', 'number', 'task_type', 'title', 'instruction', 
                  'content', 'points', 'is_ai_evaluated', 'questions']


class TaskListSerializer(serializers.ModelSerializer):
    is_completed = serializers.SerializerMethodField()
    user_score = serializers.SerializerMethodField()
    
    class Meta:
        model = Task
        fields = ['id', 'number', 'task_type', 'title', 'points', 
                  'is_ai_evaluated', 'is_completed', 'user_score']
    
    def get_is_completed(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return UserProgress.objects.filter(
                user=request.user, task=obj, completed=True
            ).exists()
        return False
    
    def get_user_score(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            progress = UserProgress.objects.filter(user=request.user, task=obj).first()
            return progress.score if progress else 0
        return 0


class UnitSerializer(serializers.ModelSerializer):
    tasks = TaskListSerializer(many=True, read_only=True)
    progress = serializers.SerializerMethodField()
    
    class Meta:
        model = Unit
        fields = ['id', 'number', 'title', 'description', 'tasks', 'progress']
    
    def get_progress(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            total = obj.tasks.count()
            completed = UserProgress.objects.filter(
                user=request.user, task__unit=obj, completed=True
            ).count()
            return {'total': total, 'completed': completed}
        return {'total': obj.tasks.count(), 'completed': 0}


class UnitListSerializer(serializers.ModelSerializer):
    tasks_count = serializers.SerializerMethodField()
    completed_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Unit
        fields = ['id', 'number', 'title', 'description', 'tasks_count', 'completed_count']
    
    def get_tasks_count(self, obj):
        return obj.tasks.count()
    
    def get_completed_count(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return UserProgress.objects.filter(
                user=request.user, task__unit=obj, completed=True
            ).count()
        return 0


class UserProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProgress
        fields = '__all__'


class VocabularySerializer(serializers.ModelSerializer):
    class Meta:
        model = Vocabulary
        fields = '__all__'


class MedicalIdiomSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalIdiom
        fields = '__all__'


class PhrasalVerbSerializer(serializers.ModelSerializer):
    class Meta:
        model = PhrasalVerb
        fields = '__all__'


class LeaderboardSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'avatar', 'points', 'level']
