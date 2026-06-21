#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIndustryDataSyncModel(AlipayModel):
    sync_content: Optional[str] = None
    sync_event: Optional[str] = None
    sync_scene: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
