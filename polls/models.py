
from django.db import models
from django.contrib.auth.models import User


class Poll(models.Model):
    question = models.CharField(max_length=255)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_polls"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    closes_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.question

class Option(models.Model):
    poll = models.ForeignKey(
        Poll,
        on_delete=models.CASCADE,
        related_name="options"
    )
    label = models.CharField(max_length=100)

    def __str__(self):
        return self.label

class Vote(models.Model):
    poll = models.ForeignKey(
        Poll,
        on_delete=models.CASCADE,
        related_name="votes"
    )
    option = models.ForeignKey(
        Option,
        on_delete=models.CASCADE,
        related_name="votes"
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="votes"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    def clean(self):
        from django.core.exceptions import ValidationError

        if self.option_id and self.poll_id:
            if self.option.poll_id != self.poll_id:
                raise ValidationError(
                    "The selected option does not belong to this poll."
                )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["poll", "user"],
                name="one_vote_per_user_per_poll"
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.poll.question}"
