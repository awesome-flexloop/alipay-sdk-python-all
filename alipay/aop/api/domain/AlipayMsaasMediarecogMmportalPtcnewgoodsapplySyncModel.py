#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PtcNewGoodsApplyRequestVo import PtcNewGoodsApplyRequestVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalPtcnewgoodsapplySyncModel(AlipayModel):
    list: Optional[List[PtcNewGoodsApplyRequestVo]] = None
