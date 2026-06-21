#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenBudget(AlipayModel):
    alert_users: Optional[str] = None
    budget_id: Optional[str] = None
    mode: Optional[str] = None
    monitor_biz_id: Optional[str] = None
    monitor_template_code: Optional[str] = None
    monitor_trigger_code: Optional[str] = None
    thresholds: Optional[str] = None
    value: Optional[str] = None
