#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalRegisterOrderNotifyModel(AlipayModel):
    action: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    appoint_part: Optional[str] = None
    cancel_reason: Optional[str] = None
    cancel_time: Optional[str] = None
    channle: Optional[str] = None
    clinic_end_time: Optional[str] = None
    clinic_start_time: Optional[str] = None
    clinic_time: Optional[str] = None
    department_id: Optional[str] = None
    doctor_id: Optional[str] = None
    doctor_name: Optional[str] = None
    fee: Optional[str] = None
    hospital_code: Optional[str] = None
    hospital_number_no: Optional[str] = None
    isv_code: Optional[str] = None
    isv_hos_dept_name: Optional[str] = None
    isv_hos_name: Optional[str] = None
    isv_user_id: Optional[str] = None
    number_id: Optional[str] = None
    number_seq_no: Optional[str] = None
    order_no: Optional[str] = None
    order_prop: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    out_order_id: Optional[str] = None
    patient_id: Optional[str] = None
    pay_time: Optional[str] = None
    pay_type: Optional[str] = None
    platform_code: Optional[str] = None
    register_date: Optional[str] = None
    register_id: Optional[str] = None
    shift_type: Optional[str] = None
