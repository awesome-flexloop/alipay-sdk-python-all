#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsState import GoodsState
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvMachinegoodsAddModel(AlipayModel):
    algorithm_goods_id: Optional[str] = None
    display_mode: Optional[str] = None
    exist_goods_state: Optional[List[GoodsState]] = None
    floor_num: Optional[str] = None
    machine_type_id: Optional[str] = None
