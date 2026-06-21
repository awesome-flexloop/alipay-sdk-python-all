#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Schedule(AlipayModel):
    async: Optional[str] = None
    open: Optional[str] = None
    param_id: Optional[str] = None
    param_name: Optional[str] = None
    period: Optional[str] = None
    period_crond_expr: Optional[str] = None
    type: Optional[str] = None
