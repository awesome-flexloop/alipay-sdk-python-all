#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopBusinessTime import ShopBusinessTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIsvShopCreateModel(AlipayModel):
    address: Optional[str] = None
    address_memo: Optional[str] = None
    attachment_list: Optional[str] = None
    biz_type: Optional[str] = None
    business_time: Optional[List[ShopBusinessTime]] = None
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    category_label: Optional[str] = None
    city_code: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    district_code: Optional[str] = None
    isv_contact_mobile: Optional[str] = None
    isv_contact_name: Optional[str] = None
    memo: Optional[str] = None
    pid: Optional[str] = None
    province_code: Optional[str] = None
    qualification_proof_list: Optional[str] = None
    qualification_proof_type: Optional[str] = None
    shop_category: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    store_id: Optional[str] = None
