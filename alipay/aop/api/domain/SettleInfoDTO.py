#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SettleDetailInfoDTO import SettleDetailInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettleInfoDTO(AlipayModel):
    settle_detail_infos: Optional[List[SettleDetailInfoDTO]] = None
    settle_period_time: Optional[str] = None
