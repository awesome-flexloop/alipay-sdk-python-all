#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmCrmYxblacklistSyncModel(AlipayModel):
    ext_info: Optional[str] = None
    invalid_time: Optional[str] = None
    mobile: Optional[str] = None
    take_time: Optional[str] = None
    tenant_id: Optional[str] = None
    user_name: Optional[str] = None
