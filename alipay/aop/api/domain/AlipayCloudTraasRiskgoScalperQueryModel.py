#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskImagePlusQueryOrderInfo import RiskImagePlusQueryOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudTraasRiskgoScalperQueryModel(AlipayModel):
    activity_info: Optional[str] = None
    apdid: Optional[str] = None
    bank_card_no: Optional[str] = None
    business_code: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    certificate_date: Optional[str] = None
    channel: Optional[str] = None
    customer_id: Optional[str] = None
    email_address: Optional[str] = None
    env_id: Optional[str] = None
    imei: Optional[str] = None
    imsi: Optional[str] = None
    industry: Optional[str] = None
    ip: Optional[str] = None
    is_employee: Optional[str] = None
    isv_pid: Optional[str] = None
    lbs: Optional[str] = None
    login_cert: Optional[str] = None
    login_phone: Optional[str] = None
    mac_address: Optional[str] = None
    mailing_address: Optional[str] = None
    mailing_phone: Optional[str] = None
    mer_pid: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    order_items_info: Optional[RiskImagePlusQueryOrderInfo] = None
    order_items_info_list: Optional[List[RiskImagePlusQueryOrderInfo]] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    registration_cert: Optional[str] = None
    registration_date: Optional[str] = None
    registration_phone: Optional[str] = None
    risk_type: Optional[str] = None
    role: Optional[str] = None
    sales_amount: Optional[str] = None
    scene: Optional[str] = None
    service: Optional[str] = None
    store_mcc_desc: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
