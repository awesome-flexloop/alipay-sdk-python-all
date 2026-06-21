#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SourceVO(AlipayModel):
    source_group: Optional[str] = None
    source_id: Optional[str] = None
    source_no: Optional[str] = None
    source_time: Optional[str] = None
    treat_date: Optional[str] = None
