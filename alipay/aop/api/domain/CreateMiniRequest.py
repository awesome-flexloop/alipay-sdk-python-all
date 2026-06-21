#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateMiniRequest(AlipayModel):
    alipay_account: Optional[str] = None
    app_name: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    is_individual: Optional[str] = None
    legal_personal_name: Optional[str] = None
    license_pic: Optional[str] = None
    out_order_no: Optional[str] = None
