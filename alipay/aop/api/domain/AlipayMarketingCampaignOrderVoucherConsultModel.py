#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemConsultRequest import ItemConsultRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignOrderVoucherConsultModel(AlipayModel):
    business_param: Optional[str] = None
    item_consult_list: Optional[List[ItemConsultRequest]] = None
    order_amount: Optional[str] = None
    scene_code: Optional[str] = None
    specified_app_id: Optional[str] = None
