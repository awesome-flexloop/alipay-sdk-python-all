#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundHistory(AlipayModel):
    amount: Optional[str] = None
    create_time: Optional[str] = None
    finish_time: Optional[str] = None
    message: Optional[str] = None
    refund_order_no: Optional[str] = None
    status: Optional[str] = None
