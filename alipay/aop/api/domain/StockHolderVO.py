#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockHolderVO(AlipayModel):
    invest_date: Optional[str] = None
    invest_rate: Optional[str] = None
    org_holder_name: Optional[str] = None
    org_holder_type: Optional[str] = None
    subscript_amt: Optional[str] = None
    subscript_amt_curcy: Optional[str] = None
