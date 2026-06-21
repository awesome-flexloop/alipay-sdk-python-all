#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskContentSyncDetectModel(AlipayModel):
    channel: Optional[str] = None
    content_type: Optional[str] = None
    data_list: Optional[str] = None
    open_id: Optional[str] = None
    products: Optional[str] = None
    request_id: Optional[str] = None
    tenants: Optional[str] = None
    user_id: Optional[str] = None
