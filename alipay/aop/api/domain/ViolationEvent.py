#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ViolationEvent(AlipayModel):
    can_appeal: Optional[str] = None
    can_rectify: Optional[str] = None
    punish_action: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_name: Optional[str] = None
    target_type: Optional[str] = None
    violation_record_id: Optional[str] = None
    violation_time: Optional[str] = None
    violation_type: Optional[str] = None
