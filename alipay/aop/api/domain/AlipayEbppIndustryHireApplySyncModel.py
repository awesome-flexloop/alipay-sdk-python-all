#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryHireApplySyncModel(AlipayModel):
    apply_id: Optional[str] = None
    apply_status: Optional[str] = None
    detail_reason: Optional[str] = None
    inappropriate_reason: Optional[str] = None
    open_id: Optional[str] = None
    operation_time: Optional[str] = None
    process_exception_reason: Optional[str] = None
    user_id: Optional[str] = None
