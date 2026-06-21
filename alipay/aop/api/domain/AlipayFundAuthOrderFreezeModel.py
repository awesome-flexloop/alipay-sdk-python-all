#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PostPayment import PostPayment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAuthOrderFreezeModel(AlipayModel):
    amount: Optional[str] = None
    auth_code: Optional[str] = None
    auth_code_type: Optional[str] = None
    business_params: Optional[str] = None
    deposit_product_mode: Optional[str] = None
    disable_pay_channels: Optional[str] = None
    enable_pay_channels: Optional[str] = None
    extra_param: Optional[str] = None
    identity_params: Optional[str] = None
    order_title: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    pay_timeout: Optional[str] = None
    payee_logon_id: Optional[str] = None
    payee_user_id: Optional[str] = None
    post_payments: Optional[List[PostPayment]] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    settle_currency: Optional[str] = None
    terminal_params: Optional[str] = None
    timeout_express: Optional[str] = None
    trans_currency: Optional[str] = None
