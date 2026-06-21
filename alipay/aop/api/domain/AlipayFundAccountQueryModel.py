#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountQueryModel(AlipayModel):
    account_product_code: Optional[str] = None
    account_scene_code: Optional[str] = None
    account_type: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_user_id: Optional[str] = None
