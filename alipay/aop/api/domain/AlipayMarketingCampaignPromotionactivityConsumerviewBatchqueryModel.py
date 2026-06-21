#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignPromotionactivityConsumerviewBatchqueryModel(AlipayModel):
    goods_ids: Optional[str] = None
    merchant_pid: Optional[str] = None
    only_current_isv: Optional[str] = None
