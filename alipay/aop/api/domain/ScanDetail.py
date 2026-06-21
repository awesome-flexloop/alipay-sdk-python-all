#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScanDetail(AlipayModel):
    scan_report: Optional[str] = None
    scan_state: Optional[str] = None
    scan_type: Optional[str] = None
