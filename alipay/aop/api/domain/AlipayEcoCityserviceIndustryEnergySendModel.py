#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EnergyExtRequest import EnergyExtRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceIndustryEnergySendModel(AlipayModel):
    ext_info: Optional[EnergyExtRequest] = None
    outer_no: Optional[str] = None
    scene: Optional[str] = None
