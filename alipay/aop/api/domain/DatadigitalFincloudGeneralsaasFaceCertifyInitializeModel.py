#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenCertifyIdentifyInfo import OpenCertifyIdentifyInfo
from alipay.aop.api.domain.OpenCertifyMerchantConfigs import OpenCertifyMerchantConfigs
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudGeneralsaasFaceCertifyInitializeModel(AlipayModel):
    biz_code: Optional[str] = None
    face_contrast_picture: Optional[str] = None
    identity_param: Optional[OpenCertifyIdentifyInfo] = None
    merchant_config: Optional[OpenCertifyMerchantConfigs] = None
    outer_order_no: Optional[str] = None
