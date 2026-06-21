#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QrCodeBusinessParam import QrCodeBusinessParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationIsvQrcodeBindModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[QrCodeBusinessParam] = None
    mini_type: Optional[str] = None
    page: Optional[str] = None
    qrcode_url: Optional[str] = None
