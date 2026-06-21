#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRepaybillModifyModel(AlipayModel):
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    bill_status: Optional[str] = None
    operation_type: Optional[str] = None
    out_request_no: Optional[str] = None
