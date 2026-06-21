#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AcquirePayFlowTransDetailInfo import AcquirePayFlowTransDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AcquirePayFlowShopInfo(AlipayModel):
    address: Optional[str] = None
    card_no: Optional[str] = None
    city: Optional[str] = None
    company_name: Optional[str] = None
    detail_list: Optional[List[AcquirePayFlowTransDetailInfo]] = None
    district: Optional[str] = None
    first_date: Optional[str] = None
    industry_level_1: Optional[str] = None
    industry_level_2: Optional[str] = None
    is_ent_shop: Optional[str] = None
    last_date: Optional[str] = None
    prevent_spam_flag: Optional[str] = None
    province: Optional[str] = None
    reg_no: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    sign_date: Optional[str] = None
    uscc: Optional[str] = None
