#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankFinanceYulibaoPriceQueryModel(AlipayModel):
    end_date: Optional[str] = None
    fund_code: Optional[str] = None
    start_date: Optional[str] = None
