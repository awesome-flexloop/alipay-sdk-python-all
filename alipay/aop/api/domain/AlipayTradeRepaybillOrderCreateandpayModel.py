#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeRepaybillOrderCreateandpayModel(AlipayModel):
    agreement_no: Optional[str] = None
    bill_no: Optional[str] = None
    extend_params: Optional[str] = None
    out_order_no: Optional[str] = None
    passback_params: Optional[str] = None
    payer_open_id: Optional[str] = None
    payer_user_id: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_payee_name: Optional[str] = None
    repay_product_code: Optional[str] = None
    repay_remark: Optional[str] = None
    repay_timeout_express: Optional[str] = None
    specify_pay_channels: Optional[str] = None
