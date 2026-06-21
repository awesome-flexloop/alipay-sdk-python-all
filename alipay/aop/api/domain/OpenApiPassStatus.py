#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiPassStatus(AlipayModel):
    provisioning_bundle_identifier: Optional[str] = None
    state: Optional[str] = None
