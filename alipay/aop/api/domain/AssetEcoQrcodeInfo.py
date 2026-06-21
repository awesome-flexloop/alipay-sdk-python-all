#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetEcoQrcodeInfo(AlipayModel):
    biz_code: Optional[str] = None
    idempotent_num: Optional[str] = None
    qrcode: Optional[str] = None
    qrcode_img_url: Optional[str] = None
    qrcode_url: Optional[str] = None
