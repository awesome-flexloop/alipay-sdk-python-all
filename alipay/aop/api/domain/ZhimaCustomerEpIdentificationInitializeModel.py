#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerEpIdentificationInitializeModel(AlipayModel):
    certify_mode: Optional[str] = None
    identity_param: Optional[str] = None
    merchant_url: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    transaction_id: Optional[str] = None
