#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenCertifyIdentityParam import OpenCertifyIdentityParam
from alipay.aop.api.domain.OpenCertifyMerchantConfig import OpenCertifyMerchantConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyOpenInitializeModel(AlipayModel):
    biz_code: Optional[str] = None
    face_contrast_picture: Optional[str] = None
    identity_param: Optional[OpenCertifyIdentityParam] = None
    merchant_config: Optional[OpenCertifyMerchantConfig] = None
    outer_order_no: Optional[str] = None
