#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseMonitorWebhookbindModifyModel(AlipayModel):
    id: Optional[str] = None
    name: Optional[str] = None
    open: Optional[str] = None
    request_body: Optional[str] = None
    request_headers: Optional[str] = None
    request_type: Optional[str] = None
    request_url: Optional[str] = None
