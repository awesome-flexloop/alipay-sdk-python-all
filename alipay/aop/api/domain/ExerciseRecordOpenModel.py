#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExerciseCourseOpenModel import ExerciseCourseOpenModel
from alipay.aop.api.domain.ExerciseDailySummaryOpenModel import ExerciseDailySummaryOpenModel
from alipay.aop.api.domain.ExerciseItemOpenModel import ExerciseItemOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExerciseRecordOpenModel(AlipayModel):
    biz_type: Optional[str] = None
    course_list: Optional[ExerciseCourseOpenModel] = None
    daily_summary: Optional[List[ExerciseDailySummaryOpenModel]] = None
    item_list: Optional[List[ExerciseItemOpenModel]] = None
    proposal_list: Optional[str] = None
    time_dimension_type: Optional[str] = None
    values: Optional[str] = None
