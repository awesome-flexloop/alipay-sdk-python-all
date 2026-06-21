#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CustomInfo import CustomInfo
from alipay.aop.api.domain.PaymentBusinessInfo import PaymentBusinessInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderIotUploadModel(AlipayModel):
    abcp_app_id: Optional[str] = None
    actual_pay_amount: Optional[str] = None
    actual_pay_time: Optional[str] = None
    business_infos: Optional[PaymentBusinessInfo] = None
    change_amount: Optional[str] = None
    custom_infos: Optional[List[CustomInfo]] = None
    fail_info: Optional[str] = None
    merchant_discount_amount: Optional[str] = None
    origin_amount: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_source: Optional[str] = None
    pay_status: Optional[str] = None
    result_type: Optional[str] = None
    source: Optional[str] = None
    trade_no: Optional[str] = None
