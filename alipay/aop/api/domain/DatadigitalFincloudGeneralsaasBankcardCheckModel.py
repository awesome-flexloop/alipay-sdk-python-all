#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudGeneralsaasBankcardCheckModel(AlipayModel):
    bankcard_no: Optional[str] = None
    biz_code: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    outer_biz_no: Optional[str] = None
    phone: Optional[str] = None
    product_type: Optional[str] = None
