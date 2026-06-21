#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignUnicardCardUseModel(AlipayModel):
    biz_memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    trade_date: Optional[str] = None
    uni_card_no: Optional[str] = None
    user_id: Optional[str] = None
