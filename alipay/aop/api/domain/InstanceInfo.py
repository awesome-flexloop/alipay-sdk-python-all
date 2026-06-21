#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstanceInfo(AlipayModel):
    content: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    instance_id: Optional[str] = None
    instance_name: Optional[str] = None
    type: Optional[str] = None
