#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfmdmMerchantCreateModel(AlipayModel):
    cert_no: Optional[str] = None
    country: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_status: Optional[str] = None
    merchant_type: Optional[str] = None
    province: Optional[str] = None
    source: Optional[str] = None
    source_id: Optional[str] = None
    source_status: Optional[str] = None
    tax_id: Optional[str] = None
