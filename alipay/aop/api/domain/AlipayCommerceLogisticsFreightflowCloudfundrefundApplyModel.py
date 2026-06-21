#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowCloudfundrefundApplyModel(AlipayModel):
    biz_no: Optional[str] = None
    cloud_fund_biz_no: Optional[str] = None
    cloud_fund_order_no: Optional[str] = None
    currency: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    participant_id: Optional[str] = None
    participant_type: Optional[str] = None
    partner_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_reason: Optional[str] = None
