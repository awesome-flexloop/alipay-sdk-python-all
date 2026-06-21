#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcEcodataSyncModel(AlipayModel):
    acquire_inst: Optional[str] = None
    agent_flag: Optional[str] = None
    agree_id: Optional[str] = None
    apply_scene: Optional[str] = None
    apply_sub_scene: Optional[str] = None
    apply_type: Optional[str] = None
    approved_load: Optional[str] = None
    axle_count: Optional[str] = None
    biz_agreement_no: Optional[str] = None
    biz_time: Optional[str] = None
    brand_model: Optional[str] = None
    card_no: Optional[str] = None
    device_no: Optional[str] = None
    engine_no: Optional[str] = None
    etc_name: Optional[str] = None
    grant_date: Optional[str] = None
    gross_mass: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    out_biz_no: Optional[str] = None
    outline_size: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    register_date: Optional[str] = None
    seller_id: Optional[str] = None
    seller_name: Optional[str] = None
    traction_mass: Optional[str] = None
    trade_no: Optional[str] = None
    unladen_mass: Optional[str] = None
    user_id: Optional[str] = None
    user_mobile: Optional[str] = None
    vehicle_ac: Optional[str] = None
    vehicle_owner_name: Optional[str] = None
    vehicle_type: Optional[str] = None
    vehicle_use_type: Optional[str] = None
    vin: Optional[str] = None
