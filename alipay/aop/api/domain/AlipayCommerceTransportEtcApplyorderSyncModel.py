#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcApplyorderSyncModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    biz_time: Optional[str] = None
    cancel_code: Optional[str] = None
    cancel_reason: Optional[str] = None
    card_no: Optional[str] = None
    censor_code: Optional[str] = None
    censor_info: Optional[str] = None
    charge_agreement_code: Optional[str] = None
    charge_agreement_no: Optional[str] = None
    charge_agreement_pid: Optional[str] = None
    corp_id: Optional[str] = None
    delivery_code: Optional[str] = None
    delivery_name: Optional[str] = None
    delivery_no: Optional[str] = None
    device_no: Optional[str] = None
    need_refund: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    trip_pay_agreement_code: Optional[str] = None
    trip_pay_agreement_no: Optional[str] = None
    trip_pay_agreement_pid: Optional[str] = None
    user_id: Optional[str] = None
    vi_license_apc: Optional[str] = None
    vi_license_brand_model: Optional[str] = None
    vi_license_car_type: Optional[str] = None
    vi_license_engine: Optional[str] = None
    vi_license_gross_mass: Optional[str] = None
    vi_license_issue_date: Optional[str] = None
    vi_license_overall_dinmension: Optional[str] = None
    vi_license_owner: Optional[str] = None
    vi_license_register_date: Optional[str] = None
    vi_license_unladen_mass: Optional[str] = None
    vi_license_use_type: Optional[str] = None
    vi_license_vin: Optional[str] = None
