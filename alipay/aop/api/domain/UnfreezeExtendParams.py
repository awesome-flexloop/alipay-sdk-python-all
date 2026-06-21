#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnfreezeExtendParams(AlipayModel):
    quit_type: Optional[str] = None
    total_discount_amount: Optional[str] = None
    total_real_pay_amount: Optional[str] = None
    total_task_count: Optional[str] = None
