#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetLogisticsRecord(AlipayModel):
    last_logistics_detail: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_gmt_modified: Optional[str] = None
    logistics_no: Optional[str] = None
    logistics_status: Optional[str] = None
    logistics_status_desc: Optional[str] = None
