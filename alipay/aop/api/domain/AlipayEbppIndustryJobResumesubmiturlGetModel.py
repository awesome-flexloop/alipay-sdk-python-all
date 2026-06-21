#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobResumesubmiturlGetModel(AlipayModel):
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    out_job_id: Optional[str] = None
    recruitment_platform_name: Optional[str] = None
    required_attributes: Optional[str] = None
    source_return_url: Optional[str] = None
    template_id: Optional[str] = None
