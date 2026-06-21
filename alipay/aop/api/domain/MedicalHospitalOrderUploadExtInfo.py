#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalHospitalOrderUploadExtInfo(AlipayModel):
    call_num_url: Optional[str] = None
    check_item: Optional[str] = None
    check_loc: Optional[str] = None
    check_num: Optional[str] = None
    check_precautions: Optional[str] = None
    check_time: Optional[str] = None
    current_num: Optional[str] = None
    department: Optional[str] = None
    dept_loc: Optional[str] = None
    dept_num: Optional[str] = None
    doctor: Optional[str] = None
    doctor_avatar: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_rank: Optional[str] = None
    expected_waiting_time: Optional[str] = None
    hospital: Optional[str] = None
    hospital_id_type: Optional[str] = None
    hospital_register_id: Optional[str] = None
    is_done_by_self: Optional[str] = None
    medical_num: Optional[str] = None
    medical_order_id: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    merchant_order_link_type: Optional[str] = None
    navigation: Optional[str] = None
    patient: Optional[str] = None
    report_url: Optional[str] = None
    scheduled_time: Optional[str] = None
    summary_tip: Optional[str] = None
    take_medicine_loc: Optional[str] = None
    take_medicine_url: Optional[str] = None
    take_num_password: Optional[str] = None
    take_num_url: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
    waiting_num: Optional[str] = None
