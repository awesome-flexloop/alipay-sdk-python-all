#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ResourceStatus import ResourceStatus
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Extension(AlipayModel):
    description: Optional[str] = None
    display_name: Optional[str] = None
    name: Optional[str] = None
    resource: Optional[ResourceStatus] = None
    status: Optional[str] = None
    type: Optional[str] = None
