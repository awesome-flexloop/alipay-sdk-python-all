#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChceckReport(AlipayModel):
    create_time: Optional[str] = None
    pdf_url: Optional[str] = None
    test_name: Optional[str] = None
    vendor_code: Optional[str] = None
