#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerCommandConfirmModel(AlipayModel):
    command_result: Optional[str] = None
    command_serial_number: Optional[str] = None
