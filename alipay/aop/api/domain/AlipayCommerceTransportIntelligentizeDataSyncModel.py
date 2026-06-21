#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeDataSyncModel(AlipayModel):
    data: Optional[str] = None
    data_type: Optional[str] = None
    request_id: Optional[str] = None
    sync_type: Optional[str] = None
