#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TravelMallRequest import TravelMallRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TravelScene(AlipayModel):
    data_list: Optional[List[TravelMallRequest]] = None
