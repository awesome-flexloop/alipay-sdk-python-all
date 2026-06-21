#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingCourseQueryModel(AlipayModel):
    course_id: Optional[str] = None
    need_edit_version: Optional[str] = None
    out_course_id: Optional[str] = None
