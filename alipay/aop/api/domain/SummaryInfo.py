#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SummaryInfo(AlipayModel):
    channel: Optional[str] = None
    public_id: Optional[str] = None
    public_name: Optional[str] = None
    status: Optional[str] = None
