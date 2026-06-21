#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeAdvanceConsultModel(AlipayModel):
    agreement_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    consult_scene: Optional[str] = None
    estimated_order_amount: Optional[str] = None
    industry_product_code: Optional[str] = None
    need_user_risk_prediction: Optional[str] = None
    out_trade_no: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    sub_merchant_type: Optional[str] = None
    trade_digest: Optional[str] = None
    user_out_binding_phone: Optional[str] = None
