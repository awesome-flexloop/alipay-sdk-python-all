#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpLeadsExpandCreateModel(AlipayModel):
    address: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    email: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mcc: Optional[str] = None
    merchant_pid: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    scene: Optional[str] = None
