#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BarLinkInfo(AlipayModel):
    action_code: Optional[str] = None
    display_name: Optional[str] = None
    link: Optional[str] = None
    log_url: Optional[str] = None
