#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalRegisterOrderSyncModel(AlipayModel):
    action: Optional[str] = None
    alipay_user_id: Optional[str] = None
    appoint_part: Optional[str] = None
    buss_type: Optional[str] = None
    campus_address: Optional[str] = None
    campus_name: Optional[str] = None
    cancel_reason: Optional[str] = None
    cancel_time: Optional[str] = None
    channel: Optional[str] = None
    clinic_end_time: Optional[str] = None
    clinic_start_time: Optional[str] = None
    clinic_time: Optional[str] = None
    disease_description: Optional[str] = None
    disease_name: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    fee: Optional[str] = None
    hint_message: Optional[str] = None
    hospital_number_no: Optional[str] = None
    isv_code: Optional[str] = None
    isv_hos_dept_name: Optional[str] = None
    isv_hos_dept_no: Optional[str] = None
    isv_hos_name: Optional[str] = None
    isv_hos_no: Optional[str] = None
    isv_user_id: Optional[str] = None
    number_id: Optional[str] = None
    number_seq_no: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    order_pay_status: Optional[str] = None
    order_prop: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    out_order_id: Optional[str] = None
    patient_id: Optional[str] = None
    patient_id_card: Optional[str] = None
    patient_id_type: Optional[str] = None
    patient_moblie: Optional[str] = None
    patient_name: Optional[str] = None
    pay_type: Optional[str] = None
    pickup_end_time: Optional[str] = None
    pickup_end_time_desc: Optional[str] = None
    platform_code: Optional[str] = None
    register_date: Optional[str] = None
    register_evaluate: Optional[str] = None
    register_id: Optional[str] = None
    register_ticket: Optional[str] = None
    scene_code: Optional[str] = None
    shift_type: Optional[str] = None
    status_reason: Optional[str] = None
    sub_scene_code: Optional[str] = None
