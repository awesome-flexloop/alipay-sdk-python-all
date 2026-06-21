#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizUnit import BizUnit
from alipay.aop.api.domain.HouseBizInfo import HouseBizInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceBizinfoSyncModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_info_id: Optional[str] = None
    biz_time: Optional[str] = None
    biz_unit_info: Optional[BizUnit] = None
    house_biz_info: Optional[HouseBizInfo] = None
    info_type: Optional[str] = None
