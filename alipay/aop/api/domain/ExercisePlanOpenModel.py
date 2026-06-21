#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExerciseCourseOpenModel import ExerciseCourseOpenModel
from alipay.aop.api.domain.ExerciseItemOpenModel import ExerciseItemOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExercisePlanOpenModel(AlipayModel):
    biz_type: Optional[str] = None
    course_list: Optional[List[ExerciseCourseOpenModel]] = None
    item_list: Optional[List[ExerciseItemOpenModel]] = None
    time_dimension_type: Optional[str] = None
    values: Optional[str] = None
