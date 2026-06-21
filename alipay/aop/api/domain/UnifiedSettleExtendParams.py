#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnifiedSettleExtendParams(AlipayModel):
    bank_memo: Optional[str] = None
    inst_order_id: Optional[str] = None
    memo: Optional[str] = None
    original_order_amount: Optional[str] = None
    refund_reason: Optional[str] = None
    settle_mode: Optional[str] = None
    trade_no: Optional[str] = None
    trans_memo: Optional[str] = None
