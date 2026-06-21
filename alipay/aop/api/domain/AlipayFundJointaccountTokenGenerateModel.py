#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountTokenGenerateModel(AlipayModel):
    biz_scene: Optional[str] = None
    expire_time: Optional[str] = None
    product_code: Optional[str] = None
    token_key: Optional[str] = None
    token_value: Optional[str] = None
