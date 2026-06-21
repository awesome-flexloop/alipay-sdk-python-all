#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EnergyExtRequest import EnergyExtRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnergyQueryRsp(AlipayModel):
    failed_msg: Optional[str] = None
    full_energy: Optional[str] = None
    item_name: Optional[str] = None
    items: Optional[EnergyExtRequest] = None
    result: Optional[str] = None
