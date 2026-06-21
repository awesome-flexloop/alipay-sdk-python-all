#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdReportConversionDataDetail(AlipayModel):
    conversion_result: Optional[str] = None
    conversion_type: Optional[str] = None
    conversion_type_name: Optional[str] = None
