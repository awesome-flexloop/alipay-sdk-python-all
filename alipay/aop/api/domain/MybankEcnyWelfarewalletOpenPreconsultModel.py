#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyWelfarewalletOpenPreconsultModel(AlipayModel):
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    open_id: Optional[str] = None
    partner_abbr_name: Optional[str] = None
    partner_id: Optional[str] = None
    phone_no: Optional[str] = None
    uid: Optional[str] = None
