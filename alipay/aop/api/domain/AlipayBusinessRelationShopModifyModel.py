#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessRelationBusinessTime import BusinessRelationBusinessTime
from alipay.aop.api.domain.BusinessRelationExtInfo import BusinessRelationExtInfo
from alipay.aop.api.domain.BusinessRelationShopAddresss import BusinessRelationShopAddresss
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationShopModifyModel(AlipayModel):
    business_address: Optional[List[BusinessRelationShopAddresss]] = None
    business_times: Optional[List[BusinessRelationBusinessTime]] = None
    cert_image: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    ext_infos: Optional[List[BusinessRelationExtInfo]] = None
    group_id: Optional[str] = None
    group_sub_type: Optional[str] = None
    group_type: Optional[str] = None
    out_door_images: Optional[str] = None
    real_shop_id: Optional[str] = None
    real_shop_logo: Optional[str] = None
    real_shop_no: Optional[str] = None
    shop_category: Optional[str] = None
    shop_name: Optional[str] = None
