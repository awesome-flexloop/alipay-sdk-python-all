#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogisticsAccountInfo import LogisticsAccountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenInstantdeliveryAccountstatusModifyModel(AlipayModel):
    logistics_account_infos: Optional[List[LogisticsAccountInfo]] = None
    out_biz_no: Optional[str] = None
