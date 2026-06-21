#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyVO import MultiCurrencyMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillAmtVo(AlipayModel):
    int_amt: Optional[MultiCurrencyMoneyVO] = None
    ovd_int_amt: Optional[MultiCurrencyMoneyVO] = None
    ovd_prin_amt: Optional[MultiCurrencyMoneyVO] = None
    pen_int_amt: Optional[MultiCurrencyMoneyVO] = None
    pen_prin_amt: Optional[MultiCurrencyMoneyVO] = None
    prin_amt: Optional[MultiCurrencyMoneyVO] = None
