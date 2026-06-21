#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepAnnualReportWebsiteInfo(AlipayModel):
    website_name: Optional[str] = None
    website_type: Optional[str] = None
    website_url: Optional[str] = None
