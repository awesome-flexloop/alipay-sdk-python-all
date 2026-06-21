#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrustFundOrder(AlipayModel):
    amount: Optional[str] = None
    channel_order_id: Optional[str] = None
    fund_status: Optional[str] = None
    pay_time: Optional[str] = None
    payee_account_no: Optional[str] = None
    payee_account_type: Optional[str] = None
    payee_name: Optional[str] = None
    payer_account_no: Optional[str] = None
    payer_account_type: Optional[str] = None
    payer_name: Optional[str] = None
    remark: Optional[str] = None
