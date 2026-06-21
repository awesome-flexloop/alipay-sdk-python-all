#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateFileDTO(AlipayModel):
    can_present: Optional[str] = None
    can_share: Optional[str] = None
    format_version: Optional[str] = None
    serial_number: Optional[str] = None
