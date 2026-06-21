#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcCertifyorderCreateModel(AlipayModel):
    car_type: Optional[str] = None
    city_code: Optional[str] = None
    license_img_required_flag: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    product_id: Optional[str] = None
    seller_id: Optional[str] = None
    user_id: Optional[str] = None
    veh_biz_scene: Optional[str] = None
    vi_license_engine: Optional[str] = None
    vi_license_vin: Optional[str] = None
