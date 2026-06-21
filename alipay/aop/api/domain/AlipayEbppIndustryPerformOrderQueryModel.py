#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryPerformOrderQueryModel(AlipayModel):
    bill_no: Optional[str] = None
    is_sub_merchant: Optional[str] = None
    out_no: Optional[str] = None
    trade_no: Optional[str] = None
