#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorOverdueInfoDTO(AlipayModel):
    overdue_amount: Optional[str] = None
    overdue_days: Optional[str] = None
    overdue_order: Optional[str] = None
    overdue_penalty: Optional[str] = None
