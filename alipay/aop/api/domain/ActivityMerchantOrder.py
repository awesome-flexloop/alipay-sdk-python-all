#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityMerchantOrder(AlipayModel):
    activity_type: Optional[str] = None
    audit_result: Optional[str] = None
    fail_reason: Optional[str] = None
    order_id: Optional[str] = None
    rate: Optional[str] = None
