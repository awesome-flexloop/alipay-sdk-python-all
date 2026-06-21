#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LmModifyItemList import LmModifyItemList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankMarketingCampaignBkpromoguardbaseLmitemmodifySyncModel(AlipayModel):
    biz_id: Optional[str] = None
    item_list: Optional[List[LmModifyItemList]] = None
    request_id: Optional[str] = None
