#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommerceAppUploadRequestContent(AlipayModel):
    activity_id: Optional[str] = None
    body: Optional[str] = None
    query: Optional[str] = None
    tenant_app_id: Optional[str] = None
