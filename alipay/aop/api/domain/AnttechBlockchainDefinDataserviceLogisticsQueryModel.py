#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SystemParam import SystemParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinDataserviceLogisticsQueryModel(AlipayModel):
    encoded_biz_param: Optional[str] = None
    sys_param: Optional[SystemParam] = None
