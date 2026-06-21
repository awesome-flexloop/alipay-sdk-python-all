#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneItemChangeSyncModel(AlipayModel):
    item_list: Optional[List[EcomItemDTO]] = None
    partner_org_id: Optional[str] = None
    product_code: Optional[str] = None
    purchase_contract_id: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None
