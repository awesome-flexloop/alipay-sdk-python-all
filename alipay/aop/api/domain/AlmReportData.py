#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlmReportData(AlipayModel):
    biz_type: Optional[str] = None
    date_type: Optional[str] = None
    report_date: Optional[str] = None
    report_name: Optional[str] = None
    report_value: Optional[str] = None
    sub_biz_type: Optional[str] = None
