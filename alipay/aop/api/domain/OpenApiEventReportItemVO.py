#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiEventReportItemVO(AlipayModel):
    dt: Optional[str] = None
    event: Optional[str] = None
    people_count: Optional[str] = None
    people_visit_count: Optional[str] = None
    people_visit_count_avg: Optional[str] = None
    property: Optional[str] = None
    property_value: Optional[str] = None
