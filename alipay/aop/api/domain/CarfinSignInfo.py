#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarfinKeyWord import CarfinKeyWord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinSignInfo(AlipayModel):
    sign_keyword: Optional[CarfinKeyWord] = None
    signer: Optional[str] = None
    time_keyword: Optional[CarfinKeyWord] = None
