#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarfinMortgageReceivedFile import CarfinMortgageReceivedFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinCarproxymaterialNotifyModel(AlipayModel):
    file_list: Optional[List[CarfinMortgageReceivedFile]] = None
    mortgage_no: Optional[str] = None
    notify_scene: Optional[str] = None
    out_proxy_no: Optional[str] = None
