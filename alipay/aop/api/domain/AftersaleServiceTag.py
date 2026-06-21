#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersaleServiceTag(AlipayModel):
    service_tag_code: Optional[str] = None
    service_tag_name: Optional[str] = None
