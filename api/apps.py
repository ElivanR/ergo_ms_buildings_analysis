from django.apps import AppConfig


class BuildingAnalysisConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'src.modules.building_analysis.api'
    verbose_name = 'Building Analysis'

    def ready(self):
        """Инициализация модуля при загрузке."""
        pass