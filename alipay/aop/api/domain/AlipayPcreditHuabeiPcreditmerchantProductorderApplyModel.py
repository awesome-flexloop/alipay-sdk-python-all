#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditmerchantProductorderApplyModel(AlipayModel):
    active_datetime: Optional[str] = None
    activity_id: Optional[str] = None
    biz_from: Optional[str] = None
    extending_info: Optional[str] = None
    from_app: Optional[str] = None
    ordered_channel: Optional[str] = None
    ordered_system_code: Optional[str] = None
    ordering_datetime: Optional[str] = None
    pid: Optional[str] = None
    ps_code: Optional[str] = None
