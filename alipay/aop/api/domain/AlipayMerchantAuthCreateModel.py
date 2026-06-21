#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AoiUser import AoiUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantAuthCreateModel(AlipayModel):
    channel_code: Optional[str] = None
    operator_id: Optional[str] = None
    role: Optional[str] = None
    scene_code: Optional[str] = None
    user_list: Optional[AoiUser] = None
