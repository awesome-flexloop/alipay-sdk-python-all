#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerAuthMutualviewApplyModel(AlipayModel):
    biz_type: Optional[str] = None
    callback_url: Optional[str] = None
    ext_biz_param: Optional[str] = None
    identity_param: Optional[str] = None
    product_param: Optional[str] = None
