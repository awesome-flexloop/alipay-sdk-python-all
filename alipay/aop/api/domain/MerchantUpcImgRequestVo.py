#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantUpcImgRequestVo(AlipayModel):
    apply_id: Optional[str] = None
    goods_upc: Optional[str] = None
    id: Optional[str] = None
    img_url: Optional[str] = None
    is_main: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_img_url: Optional[str] = None
    merchant_pid: Optional[str] = None
