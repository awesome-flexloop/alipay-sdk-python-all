#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstanceVO(AlipayModel):
    create_time: Optional[str] = None
    instance_id: Optional[str] = None
    product_name: Optional[str] = None
    state: Optional[str] = None
