#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubPrizeResult(AlipayModel):
    reduce_amount: Optional[str] = None
    sub_prize_status: Optional[str] = None
    threshold_amount: Optional[str] = None
    voucher_id: Optional[str] = None
