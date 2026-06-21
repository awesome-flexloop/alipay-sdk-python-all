#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupvFundTransferDetail(AlipayModel):
    amount: Optional[str] = None
    desc: Optional[str] = None
    occurred_time: Optional[str] = None
    settle_order_no: Optional[str] = None
    status: Optional[str] = None
    transfer_type: Optional[str] = None
