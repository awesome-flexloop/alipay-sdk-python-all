#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataMonitordeviceQualitycenterModifyModel(AlipayModel):
    asset_id: Optional[str] = None
    fault_type: Optional[str] = None
    invoke_id: Optional[str] = None
    quality_center_id: Optional[str] = None
    result: Optional[str] = None
    result_date: Optional[str] = None
    result_msg: Optional[str] = None
