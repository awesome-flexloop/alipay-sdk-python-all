#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FrShopIndexInfo import FrShopIndexInfo
from alipay.aop.api.domain.PenCaseInfo import PenCaseInfo
from alipay.aop.api.domain.PunishBreakInfo import PunishBreakInfo
from alipay.aop.api.domain.PunishedInfo import PunishedInfo
from alipay.aop.api.domain.RelatedPerformanceInfo import RelatedPerformanceInfo
from alipay.aop.api.domain.TaoBaoEcomStoreInfo import TaoBaoEcomStoreInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaoBaoEcomStoreResult(AlipayModel):
    case_info_list: Optional[List[PenCaseInfo]] = None
    ecom_shop_info: Optional[List[TaoBaoEcomStoreInfo]] = None
    fr_shop_index_info: Optional[FrShopIndexInfo] = None
    punish_break_list: Optional[List[PunishBreakInfo]] = None
    punished_list: Optional[List[PunishedInfo]] = None
    ry_pos_fr_list: Optional[List[RelatedPerformanceInfo]] = None
