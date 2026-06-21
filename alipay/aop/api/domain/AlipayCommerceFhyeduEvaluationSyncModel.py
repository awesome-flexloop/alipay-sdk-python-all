#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduAssessmentScore import EduAssessmentScore
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFhyeduEvaluationSyncModel(AlipayModel):
    assessment: Optional[str] = None
    course_id: Optional[str] = None
    course_name: Optional[str] = None
    evaluation_id: Optional[str] = None
    evaluation_time: Optional[str] = None
    evaluator: Optional[str] = None
    inst_id: Optional[str] = None
    sched_id: Optional[str] = None
    score_list: Optional[List[EduAssessmentScore]] = None
    student_id: Optional[str] = None
