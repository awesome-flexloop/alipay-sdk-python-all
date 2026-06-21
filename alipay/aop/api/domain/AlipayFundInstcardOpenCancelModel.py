#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstInfo import InstInfo
from alipay.aop.api.domain.MerchantIdentityParams import MerchantIdentityParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundInstcardOpenCancelModel(AlipayModel):
    biz_scene: Optional[str] = None
    inst_info: Optional[InstInfo] = None
    merchant_info: Optional[MerchantIdentityParams] = None
    product_code: Optional[str] = None
