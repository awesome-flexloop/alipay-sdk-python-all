#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoCumAccruedBalanceAmtDetailDTO(AlipayModel):
    cum_accrued_balance_amt: Optional[str] = None
    currency: Optional[str] = None
    po_key: Optional[str] = None
    po_line_no: Optional[str] = None
    po_no: Optional[str] = None
