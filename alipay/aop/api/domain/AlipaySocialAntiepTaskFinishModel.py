#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntiepTaskFinishModel(AlipayModel):
    condition_for_variable_award: Optional[str] = None
    finish_business_info: Optional[str] = None
    request_mode: Optional[str] = None
    request_type: Optional[str] = None
    scene_code: Optional[str] = None
    source: Optional[str] = None
    task_token: Optional[str] = None
    task_type: Optional[str] = None
    unique_id: Optional[str] = None
    zone_id: Optional[str] = None
