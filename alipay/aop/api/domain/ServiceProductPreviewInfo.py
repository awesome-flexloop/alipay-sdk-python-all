#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceProductPreviewInfo(AlipayModel):
    id: Optional[str] = None
    preview_url: Optional[str] = None
    preview_url_name: Optional[str] = None
    service_id: Optional[str] = None
