#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiEventReportCommRequest(AlipayModel):
    async_query_id: Optional[str] = None
    end_date: Optional[str] = None
    events: Optional[str] = None
    multi_app_id: Optional[str] = None
    properties: Optional[str] = None
    start_date: Optional[str] = None
