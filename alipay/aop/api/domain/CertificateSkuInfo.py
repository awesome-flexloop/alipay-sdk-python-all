#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateSkuInfo(AlipayModel):
    commodity: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    sku_id: Optional[str] = None
    title: Optional[str] = None
