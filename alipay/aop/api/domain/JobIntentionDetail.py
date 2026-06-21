#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobIntentionDetail(AlipayModel):
    city_code: Optional[str] = None
    job_type: Optional[str] = None
    salary_max: Optional[str] = None
    salary_min: Optional[str] = None
    work_nature: Optional[str] = None
