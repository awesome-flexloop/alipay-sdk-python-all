#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcInfoModifyModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    card_no: Optional[str] = None
    device_no: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    user_id: Optional[str] = None
    vi_ac: Optional[str] = None
    vi_brand_model: Optional[str] = None
    vi_car_type: Optional[str] = None
    vi_engine_no: Optional[str] = None
    vi_gross_mass: Optional[str] = None
    vi_height: Optional[str] = None
    vi_length: Optional[str] = None
    vi_license_issue_date: Optional[str] = None
    vi_license_register_date: Optional[str] = None
    vi_owner_name: Optional[str] = None
    vi_use_type: Optional[str] = None
    vi_vin: Optional[str] = None
    vi_width: Optional[str] = None
