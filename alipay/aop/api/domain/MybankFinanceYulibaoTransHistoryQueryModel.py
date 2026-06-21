#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankFinanceYulibaoTransHistoryQueryModel(AlipayModel):
    end_date: Optional[str] = None
    fund_code: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    start_date: Optional[str] = None
