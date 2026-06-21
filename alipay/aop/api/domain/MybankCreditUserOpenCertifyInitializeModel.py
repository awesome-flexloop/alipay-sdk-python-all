#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditUserOpenCertifyInitializeModel(AlipayModel):
    biz_code: Optional[str] = None
    face_contrast_picture: Optional[str] = None
    identity_param: Optional[str] = None
    merchant_config: Optional[str] = None
    outer_order_no: Optional[str] = None
