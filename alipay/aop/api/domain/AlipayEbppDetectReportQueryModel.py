#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppDetectReportQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    biz_unique_id: Optional[str] = None
    out_biz_no: Optional[str] = None
