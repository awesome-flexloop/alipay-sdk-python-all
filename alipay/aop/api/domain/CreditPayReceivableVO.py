#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.domain.CreditPayUserVO import CreditPayUserVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayReceivableVO(AlipayModel):
    clear_date: Optional[str] = None
    create_time: Optional[str] = None
    due_date: Optional[str] = None
    effective_date: Optional[str] = None
    fee_balance_amt: Optional[CreditPayMoneyVO] = None
    fee_dbt_amt: Optional[CreditPayMoneyVO] = None
    freeze_amt: Optional[CreditPayMoneyVO] = None
    grant_account: Optional[str] = None
    invalid_date: Optional[str] = None
    order_no: Optional[str] = None
    payer: Optional[CreditPayUserVO] = None
    platform_order_no: Optional[str] = None
    rct_amt: Optional[CreditPayMoneyVO] = None
    rcv_balance_amt: Optional[CreditPayMoneyVO] = None
    receivable_amt: Optional[CreditPayMoneyVO] = None
    refund_amt: Optional[CreditPayMoneyVO] = None
    status: Optional[str] = None
    trade_origin_amt: Optional[CreditPayMoneyVO] = None
    transfer_amt: Optional[CreditPayMoneyVO] = None
