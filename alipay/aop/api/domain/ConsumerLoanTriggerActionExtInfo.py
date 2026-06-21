#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumerLoanTriggerActionExtInfo(AlipayModel):
    action_type: Optional[str] = None
    entity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    paid_amount: Optional[str] = None
    paid_time: Optional[str] = None
