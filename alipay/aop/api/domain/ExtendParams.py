#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtendParams(AlipayModel):
    card_type: Optional[str] = None
    credit_ext_info: Optional[str] = None
    hb_fq_num: Optional[str] = None
    hb_fq_seller_percent: Optional[str] = None
    industry_reflux_info: Optional[str] = None
    royalty_freeze: Optional[str] = None
    specified_seller_name: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
    tc_installment_order_id: Optional[str] = None
    trade_component_order_id: Optional[str] = None
