#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogisticsExternalCarrierInfo import LogisticsExternalCarrierInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsExternalInfo(AlipayModel):
    carrier_info_list: Optional[List[LogisticsExternalCarrierInfo]] = None
    carrier_sub_count: Optional[str] = None
