#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExpenseBillItem import ExpenseBillItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseBillQueryItem(AlipayModel):
    expense_list: Optional[ExpenseBillItem] = None
    trade_no: Optional[str] = None
