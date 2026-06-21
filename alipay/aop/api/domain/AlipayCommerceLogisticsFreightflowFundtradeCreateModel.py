#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowOrderSupInfo import FreightFlowOrderSupInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowFundtradeCreateModel(AlipayModel):
    biz_no: Optional[str] = None
    body: Optional[str] = None
    currency: Optional[str] = None
    logistics_code: Optional[str] = None
    memo: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    order_source_channel: Optional[str] = None
    order_sup_info: Optional[FreightFlowOrderSupInfo] = None
    partner_id: Optional[str] = None
    pay_expire_time: Optional[str] = None
    payee_card_name: Optional[str] = None
    payee_id: Optional[str] = None
    result_callback_url: Optional[str] = None
    total_amount: Optional[str] = None
