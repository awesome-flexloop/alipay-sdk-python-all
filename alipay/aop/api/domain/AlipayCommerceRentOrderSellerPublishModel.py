#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentSubMerchant import RentSubMerchant
from alipay.aop.api.domain.RoyaltyPublishDetailInfo import RoyaltyPublishDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderSellerPublishModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    invest_app_id: Optional[str] = None
    invest_id: Optional[str] = None
    operate_type: Optional[str] = None
    order_id: Optional[str] = None
    royalty_publish_detail: Optional[List[RoyaltyPublishDetailInfo]] = None
    sub_merchant: Optional[RentSubMerchant] = None
