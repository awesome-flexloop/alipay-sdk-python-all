#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantQueryResult(AlipayModel):
    alias_name: Optional[str] = None
    cert_no: Optional[str] = None
    city: Optional[str] = None
    detail_address: Optional[str] = None
    distinct: Optional[str] = None
    mcc_code: Optional[str] = None
    merchant_type: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
