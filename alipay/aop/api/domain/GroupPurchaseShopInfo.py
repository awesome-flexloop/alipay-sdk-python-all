#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryQualificationCombineInfo import CategoryQualificationCombineInfo
from alipay.aop.api.domain.GroupPurchaseBankCard import GroupPurchaseBankCard
from alipay.aop.api.domain.GroupPurchaseSettleInfo import GroupPurchaseSettleInfo
from alipay.aop.api.domain.GroupPurchaseShopModel import GroupPurchaseShopModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseShopInfo(AlipayModel):
    bank_cards: Optional[List[GroupPurchaseBankCard]] = None
    brand_id: Optional[str] = None
    business_type: Optional[str] = None
    contact_mobile: Optional[str] = None
    main_business_category: Optional[str] = None
    operate_type: Optional[str] = None
    qualification_combines: Optional[List[CategoryQualificationCombineInfo]] = None
    settle_infos: Optional[List[GroupPurchaseSettleInfo]] = None
    shop_models: Optional[List[GroupPurchaseShopModel]] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    store_type: Optional[str] = None
