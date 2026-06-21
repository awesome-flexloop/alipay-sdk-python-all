#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceCustomsInfoCreateModel(AlipayModel):
    area_code: Optional[str] = None
    buyer_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_order_no: Optional[str] = None
    open_id: Optional[str] = None
    partner_id: Optional[str] = None
    store_id: Optional[str] = None
    user_id: Optional[str] = None
