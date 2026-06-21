#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommodityPublicExtInfos import CommodityPublicExtInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketCommodityExtendinfosAddModel(AlipayModel):
    commodity_ext_infos: Optional[List[CommodityPublicExtInfos]] = None
    commodity_id: Optional[str] = None
    user_id: Optional[str] = None
