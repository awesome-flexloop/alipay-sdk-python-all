#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentBuyerExtInfo import RentBuyerExtInfo
from alipay.aop.api.domain.RentDeliveryExtInfo import RentDeliveryExtInfo
from alipay.aop.api.domain.RentFinancingExtInfo import RentFinancingExtInfo
from alipay.aop.api.domain.RentHeadLeaseExtInfo import RentHeadLeaseExtInfo
from alipay.aop.api.domain.RentHistoricalAssetFinancingExtInfoDTO import RentHistoricalAssetFinancingExtInfoDTO
from alipay.aop.api.domain.RentItemExtInfo import RentItemExtInfo
from alipay.aop.api.domain.RentOrderExtInfo import RentOrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentExtInfo(AlipayModel):
    buyer_ext_info: Optional[RentBuyerExtInfo] = None
    delivery_ext_info: Optional[RentDeliveryExtInfo] = None
    financing_ext_info: Optional[List[RentFinancingExtInfo]] = None
    head_lease_ext_info: Optional[RentHeadLeaseExtInfo] = None
    historical_asset_financing_ext_info: Optional[RentHistoricalAssetFinancingExtInfoDTO] = None
    item_ext_info: Optional[RentItemExtInfo] = None
    order_ext_info: Optional[RentOrderExtInfo] = None
