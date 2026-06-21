#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPayafteruseCreditbizorderCreateModel(AlipayModel):
    amount_type: Optional[str] = None
    body: Optional[str] = None
    cancel_back_link: Optional[str] = None
    category_id: Optional[str] = None
    commercial_sub_mode: Optional[str] = None
    credit_commercial_mode: Optional[str] = None
    extend_params: Optional[str] = None
    order_amount: Optional[str] = None
    out_agreement_no: Optional[str] = None
    out_order_no: Optional[str] = None
    payment_total_times: Optional[str] = None
    product_code: Optional[str] = None
    return_back_link: Optional[str] = None
    stage_period_type: Optional[str] = None
    subject: Optional[str] = None
    zm_service_id: Optional[str] = None
