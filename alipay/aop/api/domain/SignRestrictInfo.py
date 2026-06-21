#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignRestrictInfo(AlipayModel):
    restrict_product: Optional[str] = None
    restrict_reason: Optional[str] = None
    restrict_reason_code: Optional[str] = None
    restrict_version: Optional[str] = None
