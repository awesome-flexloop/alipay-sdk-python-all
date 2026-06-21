#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAivisionrecgDeviceUnbindModel(AlipayModel):
    activation_code: Optional[str] = None
    isv_id: Optional[str] = None
