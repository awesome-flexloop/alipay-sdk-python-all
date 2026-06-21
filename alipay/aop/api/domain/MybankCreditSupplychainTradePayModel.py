#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Account import Account
from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainTradePayModel(AlipayModel):
    buyer: Optional[Member] = None
    channel: Optional[str] = None
    ext_data: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pre_payment_account: Optional[Account] = None
    request_id: Optional[str] = None
    sale_pd_code: Optional[str] = None
    trade_type: Optional[str] = None
