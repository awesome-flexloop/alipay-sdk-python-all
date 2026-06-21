#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneSellerActivityUnsignModel(AlipayModel):
    channel_account_id: Optional[str] = None
    channel_account_type: Optional[str] = None
    sp_code: Optional[str] = None
