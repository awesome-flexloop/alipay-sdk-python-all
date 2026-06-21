#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BillAmtVo import BillAmtVo
from alipay.aop.api.domain.MultiCurrencyMoneyVO import MultiCurrencyMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillDetailVo(AlipayModel):
    bill_account_date: Optional[str] = None
    bill_balance_detail: Optional[BillAmtVo] = None
    bill_create_date: Optional[str] = None
    bill_no: Optional[str] = None
    bill_repay_detail: Optional[BillAmtVo] = None
    bill_status: Optional[str] = None
    clear_date: Optional[str] = None
    repay_date: Optional[str] = None
    total_prin_amt: Optional[MultiCurrencyMoneyVO] = None
