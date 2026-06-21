#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IntentionAreaInfo import IntentionAreaInfo
from alipay.aop.api.domain.IntentionBaseInfo import IntentionBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntentionInfo(AlipayModel):
    area_info: Optional[IntentionAreaInfo] = None
    base_info: Optional[IntentionBaseInfo] = None
