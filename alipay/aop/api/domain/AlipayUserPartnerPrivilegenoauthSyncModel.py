#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPartnerPrivilegenoauthSyncModel(AlipayModel):
    biz_time: Optional[str] = None
    butler_use_flag: Optional[str] = None
    car_use_flag: Optional[str] = None
    city: Optional[str] = None
    compartment_number: Optional[str] = None
    current_count: Optional[str] = None
    grade: Optional[str] = None
    grade_expired_time: Optional[str] = None
    max_count: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_partner_id: Optional[str] = None
    phone_number: Optional[str] = None
    privilege_id: Optional[str] = None
    register_channel: Optional[str] = None
    scene: Optional[str] = None
    service_phone: Optional[str] = None
    station: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
    train_number: Optional[str] = None
    trans_quantum: Optional[str] = None
    travel_time: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    user_pay_amount: Optional[str] = None
    vendor: Optional[str] = None
