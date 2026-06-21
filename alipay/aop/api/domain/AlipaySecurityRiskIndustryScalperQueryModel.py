#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskpluscoreRiskQueryOrderInfo import RiskpluscoreRiskQueryOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskIndustryScalperQueryModel(AlipayModel):
    bank_card_no: Optional[str] = None
    business_code: Optional[str] = None
    business_license_no: Optional[str] = None
    cert_no: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    company_name: Optional[str] = None
    customer_id: Optional[str] = None
    district_code: Optional[str] = None
    email_address: Optional[str] = None
    imei: Optional[str] = None
    imsi: Optional[str] = None
    ip: Optional[str] = None
    is_employee: Optional[str] = None
    isv_pid: Optional[str] = None
    lbs: Optional[str] = None
    mac_address: Optional[str] = None
    mailing_address: Optional[str] = None
    mailing_phone: Optional[str] = None
    mer_pid: Optional[str] = None
    merchant_scene: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    opposing_appid: Optional[str] = None
    order_items_info: Optional[List[RiskpluscoreRiskQueryOrderInfo]] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    outlet_address: Optional[str] = None
    province_code: Optional[str] = None
    risk_type: Optional[str] = None
    role: Optional[str] = None
    sales_amount: Optional[str] = None
    scene: Optional[str] = None
    service: Optional[str] = None
    store_mcc_desc: Optional[str] = None
    store_name: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
