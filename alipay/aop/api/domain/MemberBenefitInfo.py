#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberBenefitInfo(AlipayModel):
    action_url: Optional[str] = None
    icon_url: Optional[str] = None
    title: Optional[str] = None
    value: Optional[str] = None
