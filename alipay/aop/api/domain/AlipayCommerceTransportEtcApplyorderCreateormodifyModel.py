#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcApplyorderCreateormodifyModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    apply_scene: Optional[str] = None
    apply_sub_scene: Optional[str] = None
    bank_rule_id: Optional[str] = None
    car_type: Optional[str] = None
    city_code: Optional[str] = None
    mobile_no: Optional[str] = None
    number_of_axles: Optional[str] = None
    open_id: Optional[str] = None
    order_censor_status: Optional[str] = None
    order_pay_status: Optional[str] = None
    out_order_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    product_id: Optional[str] = None
    seller_id: Optional[str] = None
    settlement_cycle: Optional[str] = None
    spu_code: Optional[str] = None
    user_id: Optional[str] = None
    veh_biz_scene: Optional[str] = None
    vi_license_apc: Optional[str] = None
    vi_license_back_img: Optional[str] = None
    vi_license_brand_model: Optional[str] = None
    vi_license_car_type: Optional[str] = None
    vi_license_engine: Optional[str] = None
    vi_license_front_img: Optional[str] = None
    vi_license_gross_mass: Optional[str] = None
    vi_license_issue_date: Optional[str] = None
    vi_license_overall_dinmension: Optional[str] = None
    vi_license_owner: Optional[str] = None
    vi_license_register_date: Optional[str] = None
    vi_license_unladen_mass: Optional[str] = None
    vi_license_use_type: Optional[str] = None
    vi_license_vin: Optional[str] = None
