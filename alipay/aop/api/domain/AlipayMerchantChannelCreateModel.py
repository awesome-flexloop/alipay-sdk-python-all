#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantChannelCreateModel(AlipayModel):
    channel_code: Optional[str] = None
    channel_name: Optional[str] = None
