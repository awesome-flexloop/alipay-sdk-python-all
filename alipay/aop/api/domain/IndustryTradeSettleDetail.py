#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryTradeSettleDetail(AlipayModel):
    amount: Optional[str] = None
    operation_dt: Optional[str] = None
    operation_serial_no: Optional[str] = None
    operation_type: Optional[str] = None
    ori_trans_in: Optional[str] = None
    ori_trans_out: Optional[str] = None
    trans_in: Optional[str] = None
    trans_out: Optional[str] = None
