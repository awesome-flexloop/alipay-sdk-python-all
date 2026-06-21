#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDeviceAudioSyncModel(AlipayModel):
    biz_tid: Optional[str] = None
    trade_id: Optional[str] = None
    trade_type: Optional[str] = None
    voice_content: Optional[str] = None
