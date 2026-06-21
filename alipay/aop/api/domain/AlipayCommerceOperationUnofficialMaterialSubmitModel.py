#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationUnofficialMaterialSubmitModel(AlipayModel):
    isv_pid: Optional[str] = None
    material_level: Optional[str] = None
    mini_app_id: Optional[str] = None
    open_seller_pid: Optional[str] = None
    qr_code_url: Optional[str] = None
    seller_checkout_pid: Optional[str] = None
    seller_checkout_smid: Optional[str] = None
    shop_id: Optional[str] = None
