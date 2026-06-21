#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeFastpayEteDidiPayModel(AlipayModel):
    body: Optional[str] = None
    extend_params: Optional[str] = None
    login_id: Optional[str] = None
    login_passwd: Optional[str] = None
    mc_notify_url: Optional[str] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_passwd: Optional[str] = None
    product_code: Optional[str] = None
    seller_id: Optional[str] = None
    subject: Optional[str] = None
    total_fee: Optional[str] = None
    user_id: Optional[str] = None
