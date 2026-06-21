#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountbookCardCreateModel(AlipayModel):
    ext_info: Optional[str] = None
    merchant_user_id: Optional[str] = None
    merchant_user_type: Optional[str] = None
    scene_code: Optional[str] = None
