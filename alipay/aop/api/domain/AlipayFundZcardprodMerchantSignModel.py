#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundZcardprodMerchantSignModel(AlipayModel):
    account_name: Optional[str] = None
    biz_scene_code: Optional[str] = None
    biz_scene_id: Optional[str] = None
    business_params: Optional[str] = None
    product_code: Optional[str] = None
