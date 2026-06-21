#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudResumeWorkExperience(AlipayModel):
    company_name: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    position_name: Optional[str] = None
    profession_id: Optional[str] = None
    profession_name: Optional[str] = None
    work_desc: Optional[str] = None
    work_end_time: Optional[str] = None
    work_start_time: Optional[str] = None
