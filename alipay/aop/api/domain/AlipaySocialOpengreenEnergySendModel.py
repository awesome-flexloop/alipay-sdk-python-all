#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnergyExtRequest import EnergyExtRequest
from alipay.aop.api.domain.GreenAction import GreenAction
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialOpengreenEnergySendModel(AlipayModel):
    action_time: Optional[str] = None
    biz_no: Optional[str] = None
    energy_app_id: Optional[str] = None
    ext_info: Optional[List[EnergyExtRequest]] = None
    green_actions: Optional[List[GreenAction]] = None
    open_id: Optional[str] = None
    pid: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
