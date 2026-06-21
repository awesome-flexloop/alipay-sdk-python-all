#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureInfoDTO(AlipayModel):
    channel: Optional[str] = None
    event_type: Optional[str] = None
    job: Optional[str] = None
    job_level: Optional[str] = None
    out_employee_id: Optional[str] = None
    product_plan_id: Optional[str] = None
    scene_code: Optional[str] = None
