#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SendCodeResult(AlipayModel):
    code: Optional[str] = None
    code_url: Optional[str] = None
    item_id: Optional[str] = None
    merchant_order_url: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    qr_code: Optional[str] = None
    sku_id: Optional[str] = None
