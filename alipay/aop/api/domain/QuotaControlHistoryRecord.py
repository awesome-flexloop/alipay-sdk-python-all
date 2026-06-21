#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaControlHistoryRecord(AlipayModel):
    fee_item_code: Optional[str] = None
    operate_time: Optional[str] = None
    rule_id: Optional[str] = None
    threshold: Optional[str] = None
    trigger_value: Optional[str] = None
