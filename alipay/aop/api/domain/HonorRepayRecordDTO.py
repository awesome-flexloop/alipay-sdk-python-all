#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorRepayRecordDTO(AlipayModel):
    out_order_no: Optional[str] = None
    out_repay_no: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_result: Optional[str] = None
    repay_status: Optional[str] = None
    repay_time: Optional[str] = None
