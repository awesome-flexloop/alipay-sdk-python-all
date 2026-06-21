#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityServiceOfflineModel(AlipayModel):
    community_short_name: Optional[str] = None
    memo: Optional[str] = None
    service_type: Optional[str] = None
