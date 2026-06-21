#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantSingleDataUploadModel(AlipayModel):
    biz_ext_params: Optional[str] = None
    data: Optional[str] = None
    linked_merchant_id: Optional[str] = None
    primary_keys: Optional[str] = None
    scene_code: Optional[str] = None
