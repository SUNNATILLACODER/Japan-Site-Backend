from django.db import models
from django.utils.translation import gettext_lazy as _


class Video(models.Model):
    video_url = models.URLField(unique=True, verbose_name=_('Video URL'))
    title = models.CharField(max_length=500, verbose_name=_('Title'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created at'))

    class Meta:
        verbose_name = _('Video')
        verbose_name_plural = _('Videos')
        db_table = 'videos'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
