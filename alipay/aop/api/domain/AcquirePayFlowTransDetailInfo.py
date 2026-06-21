#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcquirePayFlowTransDetailInfo(AlipayModel):
    alipay_total_amt: Optional[str] = None
    alipay_total_cnt: Optional[str] = None
    cash_amt: Optional[str] = None
    cash_cnt: Optional[str] = None
    credit_card_amt: Optional[str] = None
    credit_card_cnt: Optional[str] = None
    debit_card_amt: Optional[str] = None
    debit_card_cnt: Optional[str] = None
    fraud_amt: Optional[str] = None
    fraud_cnt: Optional[str] = None
    other_amt: Optional[str] = None
    other_cnt: Optional[str] = None
    total_amt: Optional[str] = None
    total_cnt: Optional[str] = None
    vintage: Optional[str] = None
    wx_total_amt: Optional[str] = None
    wx_total_cnt: Optional[str] = None
