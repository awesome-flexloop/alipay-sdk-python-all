#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FqQrCodeExtendParams import FqQrCodeExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiFqqrcodeHbfqCreateModel(AlipayModel):
    address: Optional[str] = None
    area_code: Optional[str] = None
    city_code: Optional[str] = None
    code_type: Optional[str] = None
    fqqr_code_ext_info: Optional[FqQrCodeExtendParams] = None
    materials: Optional[str] = None
    name: Optional[str] = None
    out_request_no: Optional[str] = None
    province_code: Optional[str] = None
    quantity: Optional[str] = None
    smid: Optional[str] = None
    source: Optional[str] = None
    store_id: Optional[str] = None
    street_code: Optional[str] = None
    tel: Optional[str] = None
