#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemConsultRequest import ItemConsultRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingAssetPreconsultModel(AlipayModel):
    biz_no: Optional[str] = None
    business_param: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    item_consult_list: Optional[List[ItemConsultRequest]] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    promo_info: Optional[str] = None
    promo_rule: Optional[str] = None
    scene_code: Optional[str] = None
    specified_app_id: Optional[str] = None
    user_id: Optional[str] = None
