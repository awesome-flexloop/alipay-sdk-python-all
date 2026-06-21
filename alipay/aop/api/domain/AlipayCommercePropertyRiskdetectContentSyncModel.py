#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyRiskdetectContentSyncModel(AlipayModel):
    create_time: Optional[str] = None
    device_id: Optional[str] = None
    file_key: Optional[str] = None
    file_url: Optional[str] = None
    out_content_id: Optional[str] = None
    out_device_id: Optional[str] = None
    upload_mode: Optional[str] = None
