#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingCoursecyclicalCreateModel(AlipayModel):
    course_id: Optional[str] = None
    end_date: Optional[str] = None
    schedule_description: Optional[str] = None
    shop_id: Optional[str] = None
    start_date: Optional[str] = None
