#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiShopWxloginQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    grant_type: Optional[str] = None
    js_code: Optional[str] = None
    wx_app_id: Optional[str] = None
