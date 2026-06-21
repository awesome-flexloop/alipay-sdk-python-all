#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankFinanceYulibaoCapitalRansomModel(AlipayModel):
    amount: Optional[str] = None
    currency: Optional[str] = None
    fund_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    ransom_mode: Optional[str] = None
