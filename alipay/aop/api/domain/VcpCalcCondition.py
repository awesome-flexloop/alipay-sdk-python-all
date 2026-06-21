#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VcpCalcCondition(AlipayModel):
    condition_item_ids: Optional[str] = None
    from_amount: Optional[str] = None
    from_time: Optional[str] = None
    item_ids: Optional[str] = None
    threshold_amount_type: Optional[str] = None
    threshold_count: Optional[str] = None
    to_amount: Optional[str] = None
    to_time: Optional[str] = None
