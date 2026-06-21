#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonMerchantsignQueryModel(AlipayModel):
    scene: Optional[str] = None
    sign_pid: Optional[str] = None
