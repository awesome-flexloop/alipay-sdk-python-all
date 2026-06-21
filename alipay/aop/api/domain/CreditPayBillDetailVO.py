#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayBillDetailVO(AlipayModel):
    bill_date: Optional[str] = None
    bill_no: Optional[str] = None
    bill_term_desc: Optional[str] = None
    repay_date: Optional[str] = None
    repay_fee_amt: Optional[CreditPayMoneyVO] = None
    repay_int_amt: Optional[CreditPayMoneyVO] = None
    repay_prin_amt: Optional[CreditPayMoneyVO] = None
    total_repay_amt: Optional[CreditPayMoneyVO] = None
