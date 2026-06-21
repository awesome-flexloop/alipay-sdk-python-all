#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudTraasRiskgoBaddebtQueryModel(AlipayModel):
    activity_info: Optional[str] = None
    apdid: Optional[str] = None
    business_code: Optional[str] = None
    cert_no: Optional[str] = None
    env_id: Optional[str] = None
    industry: Optional[str] = None
    ip: Optional[str] = None
    isv_pid: Optional[str] = None
    lbs: Optional[str] = None
    mer_pid: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    risk_type: Optional[str] = None
    role: Optional[str] = None
    scene: Optional[str] = None
    service: Optional[str] = None
    service_category: Optional[str] = None
    total_amount: Optional[str] = None
    total_quantity: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
