#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReportConfigVO(AlipayModel):
    job_codes: Optional[str] = None
    link_url: Optional[str] = None
    report_type: Optional[str] = None
