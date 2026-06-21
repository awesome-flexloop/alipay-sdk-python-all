#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServicepackageRefundInfo(AlipayModel):
    operator_role: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_status: Optional[str] = None
