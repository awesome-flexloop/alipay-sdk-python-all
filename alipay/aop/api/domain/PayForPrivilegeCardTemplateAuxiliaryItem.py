#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayForPrivilegeCardTemplateAuxiliaryItem(AlipayModel):
    key: Optional[str] = None
    label: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
    value: Optional[str] = None
