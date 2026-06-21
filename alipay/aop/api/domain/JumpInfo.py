#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JumpInfo(AlipayModel):
    app_identifier: Optional[str] = None
    applink_url: Optional[str] = None
    normal_url: Optional[str] = None
    scheme_url: Optional[str] = None
