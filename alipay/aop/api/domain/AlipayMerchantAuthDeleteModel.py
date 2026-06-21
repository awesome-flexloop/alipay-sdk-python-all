#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantAuthDeleteModel(AlipayModel):
    channel_code: Optional[str] = None
    operator_id: Optional[str] = None
    role: Optional[str] = None
    scene_code: Optional[str] = None
    user_id_list: Optional[str] = None
