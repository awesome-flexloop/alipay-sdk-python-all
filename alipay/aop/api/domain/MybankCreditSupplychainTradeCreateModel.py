#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Account import Account
from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainTradeCreateModel(AlipayModel):
    buyer: Optional[Member] = None
    c_repay_plan: Optional[str] = None
    channel: Optional[str] = None
    expire_date: Optional[str] = None
    ext_data: Optional[str] = None
    file_link: Optional[str] = None
    out_order_no: Optional[str] = None
    out_order_title: Optional[str] = None
    pay_account: Optional[Account] = None
    rcv_account: Optional[Account] = None
    request_id: Optional[str] = None
    sale_pd_code: Optional[str] = None
    seller: Optional[Member] = None
    trade_amount: Optional[str] = None
    trade_type: Optional[str] = None
