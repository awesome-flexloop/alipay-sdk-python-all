#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRepaybillQueryModel(AlipayModel):
    bill_no: Optional[str] = None
    bill_product: Optional[str] = None
    out_bill_no: Optional[str] = None
    user_id: Optional[str] = None
