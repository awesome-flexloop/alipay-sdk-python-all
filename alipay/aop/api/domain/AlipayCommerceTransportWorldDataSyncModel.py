#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportWorldDataSyncModel(AlipayModel):
    biz_data: Optional[str] = None
    event_no: Optional[str] = None
    event_type: Optional[str] = None
    source: Optional[str] = None
    sync_data: Optional[str] = None
    user_id: Optional[str] = None
