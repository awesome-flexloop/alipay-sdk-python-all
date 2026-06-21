#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportWorldCardscriptQueryModel(AlipayModel):
    script_name: Optional[str] = None
    script_type: Optional[str] = None
