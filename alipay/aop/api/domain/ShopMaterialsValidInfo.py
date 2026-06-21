#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopMaterialsValidInfo(AlipayModel):
    chip_id: Optional[str] = None
    desk_no: Optional[str] = None
    materials_instance_id: Optional[str] = None
    nfc_url: Optional[str] = None
    production_ext_info: Optional[str] = None
    qr_code_url: Optional[str] = None
    shop_order_no: Optional[str] = None
