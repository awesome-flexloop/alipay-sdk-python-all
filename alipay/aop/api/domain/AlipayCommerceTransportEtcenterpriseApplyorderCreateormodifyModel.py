#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseApplyorderCreateormodifyModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    engine_no: Optional[str] = None
    mobile_no: Optional[str] = None
    order_censor_status: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    seller_id: Optional[str] = None
    vi_vin: Optional[str] = None
