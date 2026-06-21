#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeviceSalesParticipate import DeviceSalesParticipate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BindApplyResult(AlipayModel):
    apply_status: Optional[str] = None
    device_bind_status: Optional[str] = None
    device_bind_time: Optional[str] = None
    error_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    sales_participate: Optional[DeviceSalesParticipate] = None
