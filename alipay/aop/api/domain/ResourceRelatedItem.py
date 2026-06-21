#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResourceRelatedItem(AlipayModel):
    resource_ask_url: Optional[str] = None
    resource_id: Optional[str] = None
    resource_type: Optional[str] = None
    resource_url: Optional[str] = None
