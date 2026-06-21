#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiEventReportCommRequest import OpenApiEventReportCommRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoEventreportEventoverviewQueryModel(AlipayModel):
    event_request: Optional[OpenApiEventReportCommRequest] = None
