#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LmDeleteItemList import LmDeleteItemList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankMarketingCampaignBkpromoguardbaseLmitemdeleteSyncModel(AlipayModel):
    biz_id: Optional[str] = None
    item_id_list: Optional[LmDeleteItemList] = None
    request_id: Optional[str] = None
