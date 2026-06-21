#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MonitorInfo import MonitorInfo
from alipay.aop.api.domain.PayeeInfo import PayeeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodeApplySendModel(AlipayModel):
    complain_url: Optional[str] = None
    fund_type: Optional[str] = None
    monitor_info: Optional[MonitorInfo] = None
    out_apply_id: Optional[str] = None
    payee_info: Optional[PayeeInfo] = None
    scene_type: Optional[str] = None
    smid: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
