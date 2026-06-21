#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseActivedorderCreateModel(AlipayModel):
    agent_cert_no: Optional[str] = None
    agent_cert_type: Optional[str] = None
    agent_name: Optional[str] = None
    biz_time: Optional[str] = None
    card_no: Optional[str] = None
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    device_no: Optional[str] = None
    engine_no: Optional[str] = None
    mobile_no: Optional[str] = None
    order_status: Optional[str] = None
    out_biz_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    seller_id: Optional[str] = None
    vi_ac: Optional[str] = None
    vi_grant_date: Optional[str] = None
    vi_gross_mass: Optional[str] = None
    vi_height: Optional[str] = None
    vi_length: Optional[str] = None
    vi_model_name: Optional[str] = None
    vi_owner_name: Optional[str] = None
    vi_register_date: Optional[str] = None
    vi_vin: Optional[str] = None
    vi_width: Optional[str] = None
