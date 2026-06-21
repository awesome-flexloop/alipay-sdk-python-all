#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDmpserviceCreateModel(AlipayModel):
    conversion_id: Optional[str] = None
    conversion_time: Optional[str] = None
    conversion_type: Optional[str] = None
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    event_type: Optional[str] = None
    ext_info: Optional[str] = None
    is_conversion: Optional[str] = None
    request_id: Optional[str] = None
    source: Optional[str] = None
    track_url: Optional[str] = None
    user_id: Optional[str] = None
