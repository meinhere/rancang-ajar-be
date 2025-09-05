"""
Database schemas.

This module serves as a central point to import all database schemas.
"""

from .activity_descriptions_schema import ActivityDescriptionsSchema
from .assesment_d_schema import AssesmentDSchema
from .assesment_h_schema import AssesmentHSchema
from .chapters_schema import ChaptersSchema
from .curriculums_schema import CurriculumsSchema
from .evaluations_schema import EvaluationsSchema
from .evaluation_types_schema import EvaluationTypesSchema
from .facilities_infrastructures_schema import FacilitiesInfrastructuresSchema
from .facility_infrastructure_d_schema import FacilityInfrastructureDSchema
from .facility_infrastructure_h_schema import FacilityInfrastructureHSchema
from .grade_levels_schema import GradeLevelsSchema
from .learning_standards_schema import LearningStandardsSchema
from .lesson_approachs_schema import LessonApproachsSchema
from .lesson_assesments_schema import LessonAssesmentsSchema
from .lesson_descriptions_schema import LessonDescriptionsSchema
from .lesson_fases_schema import LessonFasesSchema
from .lesson_methods_schema import LessonMethodsSchema
from .lesson_models_schema import LessonModelsSchema
from .lesson_model_d_schema import LessonModelDSchema
from .lesson_model_h_schema import LessonModelHSchema
from .lesson_plans_schema import LessonPlansSchema
from .lesson_preparations_schema import LessonPreparationsSchema
from .lesson_sections_schema import LessonSectionsSchema
from .lesson_steps_schema import LessonStepsSchema
from .meet_lesson_scenario_schema import MeetLessonScenarioSchema
from .questions_schema import QuestionsSchema
from .schools_schema import SchoolsSchema
from .student_actiity_h_schema import StudentActivityHSchema
from .student_activity_d_schema import StudentActivityDSchema
from .student_settings_schema import StudentSettingsSchema
from .subjects_schema import SubjectsSchema
from .sub_chapters_schema import SubChaptersSchema
from .users_schema import UsersSchema
from .user_schools_schema import UserSchoolsSchema

__all__ = [
    "ActivityDescriptionsSchema",
    "AssesmentDSchema",
    "AssesmentHSchema",
    "ChaptersSchema",
    "CurriculumsSchema",
    "EvaluationsSchema",
    "EvaluationTypesSchema",
    "FacilitiesInfrastructuresSchema",
    "FacilityInfrastructureDSchema",
    "FacilityInfrastructureHSchema",
    "GradeLevelsSchema",
    "LearningStandardsSchema",
    "LessonApproachsSchema",
    "LessonAssesmentsSchema",
    "LessonDescriptionsSchema",
    "LessonFasesSchema",
    "LessonMethodsSchema",
    "LessonModelsSchema",
    "LessonModelDSchema",
    "LessonModelHSchema",
    "LessonPlansSchema",
    "LessonPreparationsSchema",
    "LessonSectionsSchema",
    "LessonStepsSchema",
    "MeetLessonScenarioSchema",
    "QuestionsSchema",
    "SchoolsSchema",
    "StudentActivityHSchema",
    "StudentActivityDSchema",
    "StudentSettingsSchema",
    "SubjectsSchema",
    "SubChaptersSchema",
    "UsersSchema",
    "UserSchoolsSchema",
]
