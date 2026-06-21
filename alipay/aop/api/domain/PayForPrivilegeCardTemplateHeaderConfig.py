#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayForPrivilegeCardTemplateHeaderConfig(AlipayModel):
    logo: Optional[str] = None
    strip: Optional[str] = None
    title: Optional[str] = None
