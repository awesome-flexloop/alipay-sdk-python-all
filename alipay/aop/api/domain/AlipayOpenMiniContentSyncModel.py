#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniContentSyncModel(AlipayModel):
    content_data: Optional[str] = None
    content_type: Optional[str] = None
    extend_info: Optional[str] = None
    operation: Optional[str] = None
