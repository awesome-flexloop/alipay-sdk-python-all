#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayFlowTransDetailInfoModel(AlipayModel):
    alipay_total_amt: Optional[str] = None
    alipay_total_cnt: Optional[str] = None
    all_days: Optional[str] = None
    cash_amt: Optional[str] = None
    cash_cnt: Optional[str] = None
    credit_card_amt: Optional[str] = None
    credit_card_cnt: Optional[str] = None
    custom_num: Optional[str] = None
    debit_card_amt: Optional[str] = None
    debit_card_cnt: Optional[str] = None
    failed_amt: Optional[str] = None
    failed_cnt: Optional[str] = None
    fraud_amt: Optional[str] = None
    fraud_cnt: Optional[str] = None
    high_amt: Optional[str] = None
    high_cnt: Optional[str] = None
    high_frequency_custom: Optional[str] = None
    max_amt: Optional[str] = None
    max_day_amt: Optional[str] = None
    max_day_cnt: Optional[str] = None
    min_amt: Optional[str] = None
    min_day_amt: Optional[str] = None
    min_day_cnt: Optional[str] = None
    night_amt: Optional[str] = None
    night_cnt: Optional[str] = None
    other_amt: Optional[str] = None
    other_cnt: Optional[str] = None
    pct_90_ord_amt: Optional[str] = None
    pct_95_ord_amt: Optional[str] = None
    repeat_custom: Optional[str] = None
    repeat_custom_amt: Optional[str] = None
    repeat_custom_cnt: Optional[str] = None
    total_amt: Optional[str] = None
    total_cnt: Optional[str] = None
    vintage: Optional[str] = None
    wee_hours_amt: Optional[str] = None
    wee_hours_cnt: Optional[str] = None
    weekend_amt: Optional[str] = None
    weekend_cnt: Optional[str] = None
    wx_total_amt: Optional[str] = None
    wx_total_cnt: Optional[str] = None
