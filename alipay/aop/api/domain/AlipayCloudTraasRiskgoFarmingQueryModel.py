#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudTraasRiskgoFarmingQueryModel(AlipayModel):
    activity_info: Optional[str] = None
    bank_card_no: Optional[str] = None
    business_code: Optional[str] = None
    cert_no: Optional[str] = None
    company_name: Optional[str] = None
    env_id: Optional[str] = None
    industry: Optional[str] = None
    ip: Optional[str] = None
    isv_pid: Optional[str] = None
    lbs: Optional[str] = None
    mer_pid: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    outlet_address: Optional[str] = None
    risk_type: Optional[str] = None
    role: Optional[str] = None
    sales_amount: Optional[str] = None
    scene: Optional[str] = None
    service: Optional[str] = None
    store_mcc_desc: Optional[str] = None
    store_name: Optional[str] = None
    user_id: Optional[str] = None
