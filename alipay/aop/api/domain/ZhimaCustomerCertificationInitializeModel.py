#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerCertificationInitializeModel(AlipayModel):
    biz_code: Optional[str] = None
    ext_biz_param: Optional[str] = None
    face_contrast_picture: Optional[str] = None
    identity_param: Optional[str] = None
    linked_merchant_id: Optional[str] = None
    merchant_config: Optional[str] = None
    product_code: Optional[str] = None
    transaction_id: Optional[str] = None
