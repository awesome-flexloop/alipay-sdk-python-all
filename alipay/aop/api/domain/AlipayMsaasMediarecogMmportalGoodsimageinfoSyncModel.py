#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsImageInfo import GoodsImageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalGoodsimageinfoSyncModel(AlipayModel):
    algorithm_id: Optional[str] = None
    img_infos: Optional[List[GoodsImageInfo]] = None
