#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JinyouTestFour import JinyouTestFour
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskMsgtoMsgFreezeModel(AlipayModel):
    c_ka: Optional[str] = None
    cert_no: Optional[str] = None
    city_code: Optional[JinyouTestFour] = None
    license_expiry_date: Optional[str] = None
    x_dd: Optional[str] = None
    x_open_id: Optional[str] = None
