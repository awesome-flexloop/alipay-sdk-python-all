#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantDataUploadInitializeModel(AlipayModel):
    linked_merchant_id: Optional[str] = None
    scene_code: Optional[str] = None
