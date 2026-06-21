#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsHoteleventSyncModel(AlipayModel):
    event_config: Optional[str] = None
    event_type: Optional[str] = None
    ftoken: Optional[str] = None
    page: Optional[str] = None
    target_app_id: Optional[str] = None
