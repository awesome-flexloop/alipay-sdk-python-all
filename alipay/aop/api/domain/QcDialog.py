#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QcDialog(AlipayModel):
    content: Optional[str] = None
    end_offset: Optional[str] = None
    end_time: Optional[str] = None
    index: Optional[str] = None
    role: Optional[str] = None
    start_offset: Optional[str] = None
    start_time: Optional[str] = None
