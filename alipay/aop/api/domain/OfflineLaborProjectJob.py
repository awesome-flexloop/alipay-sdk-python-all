#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflineLaborProjectJob(AlipayModel):
    edu_level: Optional[str] = None
    experience_level: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    job_type: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
    register_url: Optional[str] = None
    status: Optional[str] = None
