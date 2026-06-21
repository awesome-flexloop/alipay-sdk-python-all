#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryOfflinelaborProjectQueryModel(AlipayModel):
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
