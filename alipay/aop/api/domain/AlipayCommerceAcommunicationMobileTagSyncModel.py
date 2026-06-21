#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationMobileTagSyncModel(AlipayModel):
    bind_ai: Optional[str] = None
    bind_replay: Optional[str] = None
    biz_type: Optional[str] = None
    has_device: Optional[str] = None
    mobile_hash: Optional[str] = None
    province: Optional[str] = None
