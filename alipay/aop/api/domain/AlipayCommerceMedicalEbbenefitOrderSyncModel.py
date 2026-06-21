#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEbbenefitOrderSyncModel(AlipayModel):
    company_id: Optional[str] = None
    doctor_avatar_url: Optional[str] = None
    doctor_department: Optional[str] = None
    doctor_education_title: Optional[str] = None
    doctor_hospital: Optional[str] = None
    doctor_hospital_level: Optional[str] = None
    doctor_name: Optional[str] = None
    doctor_title: Optional[str] = None
    eb_user_id: Optional[str] = None
    inquiry_mode: Optional[str] = None
    member_age: Optional[str] = None
    member_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_id: Optional[str] = None
    order_im_url: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_doctor_id: Optional[str] = None
    out_member_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_parent_order_id: Optional[str] = None
    out_sub_user_id: Optional[str] = None
    out_user_id: Optional[str] = None
    product_id: Optional[str] = None
    provide_company_id: Optional[str] = None
    self_funded: Optional[str] = None
    sync_type: Optional[str] = None
