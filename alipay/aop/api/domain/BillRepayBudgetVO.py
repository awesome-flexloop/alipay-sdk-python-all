#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyVO import MultiCurrencyMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillRepayBudgetVO(AlipayModel):
    apply_amount: Optional[MultiCurrencyMoneyVO] = None
    bill_no: Optional[str] = None
    should_repay_int_amt: Optional[MultiCurrencyMoneyVO] = None
    should_repay_pen_amt: Optional[MultiCurrencyMoneyVO] = None
    should_repay_prin_amt: Optional[MultiCurrencyMoneyVO] = None
