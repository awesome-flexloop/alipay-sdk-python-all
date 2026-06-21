#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspUserfordeviceCreateModel(AlipayModel):
    address: Optional[str] = None
    area_code: Optional[str] = None
    area_name: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    component_out_id: Optional[str] = None
    ext: Optional[str] = None
    isv_pid: Optional[str] = None
    nation: Optional[str] = None
    org_out_id: Optional[str] = None
    phone: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    unique_id: Optional[str] = None
