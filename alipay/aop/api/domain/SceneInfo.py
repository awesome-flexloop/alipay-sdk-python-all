#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneInfo(AlipayModel):
    cert_no: Optional[str] = None
    company_id: Optional[str] = None
    company_name: Optional[str] = None
    employer_visit: Optional[str] = None
    job_category: Optional[str] = None
    job_category_id: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    open_id: Optional[str] = None
    scene_time: Optional[str] = None
    self_visit: Optional[str] = None
    source: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
