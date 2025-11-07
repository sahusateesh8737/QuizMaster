from rest_framework import serializers
from .models import LeaderboardEntry, UserBadge, UserStatistics


class LeaderboardSerializer(serializers.ModelSerializer):
    """Serializer for leaderboard entries."""
    
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    user_avatar = serializers.CharField(source='user.avatar', read_only=True)
    
    class Meta:
        model = LeaderboardEntry
        fields = ('id', 'rank', 'user', 'user_name', 'user_avatar', 'score', 'percentage', 'is_passed', 'time_spent', 'attempt_date')


class UserBadgeSerializer(serializers.ModelSerializer):
    """Serializer for user badges."""
    
    class Meta:
        model = UserBadge
        fields = ('id', 'badge_type', 'title', 'description', 'icon', 'earned_at')


class UserStatisticsSerializer(serializers.ModelSerializer):
    """Serializer for user statistics."""
    
    class Meta:
        model = UserStatistics
        fields = (
            'total_quizzes_taken', 'total_quizzes_passed', 'total_quizzes_failed',
            'average_score', 'highest_score', 'lowest_score',
            'total_time_spent', 'total_questions_attempted', 'total_questions_correct',
            'pass_rate', 'accuracy_rate', 'last_attempt', 'updated_at'
        )
        read_only_fields = fields
