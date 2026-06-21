#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateSecondaryOperationDTO(AlipayModel):
    need_write_off: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
