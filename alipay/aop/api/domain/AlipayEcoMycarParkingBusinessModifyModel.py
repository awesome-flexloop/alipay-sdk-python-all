#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingBusinessModifyModel(AlipayModel):
    agreement_appid: Optional[str] = None
    parking_id: Optional[str] = None
