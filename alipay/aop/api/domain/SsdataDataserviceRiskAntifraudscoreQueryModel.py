#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceRiskAntifraudscoreQueryModel(AlipayModel):
    address: Optional[str] = None
    bank_card: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    email: Optional[str] = None
    imei: Optional[str] = None
    ip: Optional[str] = None
    mac: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    partner_id: Optional[str] = None
    wifimac: Optional[str] = None
