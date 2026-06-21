#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CustomerTag import CustomerTag
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomerEntity(AlipayModel):
    code: Optional[str] = None
    desc: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    tags: Optional[List[CustomerTag]] = None
