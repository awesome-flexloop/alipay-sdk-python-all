#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundUserinfoCheckModel(AlipayModel):
    biz_scene: Optional[str] = None
    encrypted_user_info: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    salt: Optional[str] = None
    user_id: Optional[str] = None
