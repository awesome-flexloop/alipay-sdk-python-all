#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApplyGoodsInfo import ApplyGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvGoodsApplyModel(AlipayModel):
    batch_num: Optional[str] = None
    goods_infos: Optional[List[ApplyGoodsInfo]] = None
    machine_type_id: Optional[str] = None
