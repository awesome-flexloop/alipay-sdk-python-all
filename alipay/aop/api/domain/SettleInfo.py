#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SettleDetailInfo import SettleDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleInfo(AlipayModel):
    settle_detail_infos: Optional[List[SettleDetailInfo]] = None
    settle_period_time: Optional[str] = None
