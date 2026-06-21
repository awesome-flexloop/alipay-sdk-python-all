#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcRecyclinginvoiceFarmerQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    farmer_id: Optional[str] = None
    proxy_cert_no: Optional[str] = None
