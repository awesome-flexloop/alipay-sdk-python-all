#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudResumePositionIntention(AlipayModel):
    intention_city: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    profession_id: Optional[str] = None
    profession_name: Optional[str] = None
    salary_max: Optional[str] = None
    salary_min: Optional[str] = None
    salary_unit: Optional[str] = None
    work_property: Optional[str] = None
