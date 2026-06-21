#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportNdeviceEventSyncModel(AlipayModel):
    biz_event_identity: Optional[str] = None
    biz_event_type: Optional[str] = None
    channel: Optional[str] = None
    sn: Optional[str] = None
