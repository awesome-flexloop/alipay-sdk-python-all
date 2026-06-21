#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceBusinessAnalysisCreateModel(AlipayModel):
    business_code: Optional[str] = None
    mall_id: Optional[str] = None
    mall_range: Optional[str] = None
    partner_id: Optional[str] = None
    schedule_end_date: Optional[str] = None
    schedule_start_date: Optional[str] = None
    schedule_type: Optional[str] = None
    task_name: Optional[str] = None
