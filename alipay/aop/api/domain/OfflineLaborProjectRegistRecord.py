#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflineLaborProjectRegistRecord(AlipayModel):
    alipay_account: Optional[str] = None
    alipay_register_id: Optional[str] = None
    birth_date: Optional[str] = None
    certified: Optional[str] = None
    face_auth_status: Optional[str] = None
    gender: Optional[str] = None
    health_cert: Optional[str] = None
    id_card_number: Optional[str] = None
    job_name: Optional[str] = None
    open_id: Optional[str] = None
    out_regist_id: Optional[str] = None
    out_register_id: Optional[str] = None
    out_register_no: Optional[str] = None
    phone_number: Optional[str] = None
    project_name: Optional[str] = None
    register_time: Optional[str] = None
    social_risk_desc: Optional[str] = None
    social_risk_info: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
