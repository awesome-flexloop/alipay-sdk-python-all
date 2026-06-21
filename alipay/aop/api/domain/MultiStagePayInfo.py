#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MultiStagePayLineInfo import MultiStagePayLineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiStagePayInfo(AlipayModel):
    payment_mode: Optional[str] = None
    stage_lines: Optional[List[MultiStagePayLineInfo]] = None
    total_payment_amount: Optional[str] = None
