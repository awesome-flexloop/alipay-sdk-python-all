#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPhoneInfo import CreditPhoneInfo
from alipay.aop.api.domain.CreditPhoneRiskInfo import CreditPhoneRiskInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationCreditphoneOrderPrecreateModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_time: Optional[str] = None
    credit_phone_info: Optional[CreditPhoneInfo] = None
    detail_url: Optional[str] = None
    freeze_amount: Optional[str] = None
    inst_sign_aisle_data: Optional[str] = None
    out_order_no: Optional[str] = None
    risk_info: Optional[CreditPhoneRiskInfo] = None
    source_id: Optional[str] = None
