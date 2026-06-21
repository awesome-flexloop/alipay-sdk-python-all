#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExerciseCourseOpenModel(AlipayModel):
    biz_type: Optional[str] = None
    classroom: Optional[str] = None
    course_detail_url: Optional[str] = None
    craftsman_id: Optional[str] = None
    craftsman_name: Optional[str] = None
    craftsman_title: Optional[str] = None
    end_time: Optional[str] = None
    external_course_id: Optional[str] = None
    name: Optional[str] = None
    source_type: Optional[str] = None
    start_time: Optional[str] = None
