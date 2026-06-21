#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinAttachment(AlipayModel):
    agreement_code: Optional[str] = None
    file_path: Optional[str] = None
    file_suffix: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None
